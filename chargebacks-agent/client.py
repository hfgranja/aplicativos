"""Agente que tenta acessar os endpoints da API de Chargebacks e relata o resultado.

Uso:
    export CB_API_KEY="..."          # header x-api-key (API Gateway)
    # ou
    export CB_BEARER_TOKEN="..."     # header Authorization: Bearer ...

    python client.py --pv 123456 --chargeback-id ABC --matriz 000000
    python client.py --only historico-matriz --matriz 000000
    python client.py --dry-run       # só monta as URLs, não faz requisição

Parâmetros de path não fornecidos recebem um placeholder de exemplo, apenas para
montar a URL; nesse caso o endpoint é marcado como SKIPPED_NO_PARAM e não é
chamado, evitando requisições com dados inválidos.

Autenticação e valores sensíveis NUNCA ficam no código — somente em env vars.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time

import requests

from endpoints import DEFAULT_BASE_URL, ENDPOINTS, Endpoint


def build_session(timeout: float) -> requests.Session:
    session = requests.Session()
    headers = {
        "Accept": "application/json",
        "User-Agent": "chargebacks-agent/1.0",
    }
    api_key = os.getenv("CB_API_KEY")
    bearer = os.getenv("CB_BEARER_TOKEN")
    if api_key:
        headers["x-api-key"] = api_key
    if bearer:
        headers["Authorization"] = f"Bearer {bearer}"
    session.headers.update(headers)
    # guarda o timeout no objeto para uso posterior
    session.request_timeout = timeout  # type: ignore[attr-defined]
    return session


def resolve_path(ep: Endpoint, params: dict[str, str]) -> tuple[str, list[str]]:
    """Substitui placeholders no path. Retorna (path, parametros_faltando)."""
    path = ep.path
    missing: list[str] = []
    for p in ep.path_params:
        value = params.get(p)
        if value is None or value == "":
            missing.append(p)
            value = f"{{{p}}}"  # mantém o placeholder visível
        path = path.replace(f"{{{p}}}", str(value))
    return path, missing


def call(session: requests.Session, base_url: str, ep: Endpoint,
         params: dict[str, str], dry_run: bool) -> dict:
    path, missing = resolve_path(ep, params)
    url = f"{base_url}{path}"
    result = {
        "name": ep.name,
        "method": ep.method,
        "url": url,
        "status": None,
        "latency_ms": None,
        "outcome": None,
        "detail": "",
    }

    if missing:
        result["outcome"] = "SKIPPED_NO_PARAM"
        result["detail"] = f"faltando: {', '.join(missing)}"
        return result

    if dry_run:
        result["outcome"] = "DRY_RUN"
        return result

    timeout = getattr(session, "request_timeout", 15.0)
    started = time.perf_counter()
    try:
        resp = session.request(ep.method, url, timeout=timeout)
        result["latency_ms"] = round((time.perf_counter() - started) * 1000, 1)
        result["status"] = resp.status_code
        result["outcome"] = "OK" if resp.ok else "HTTP_ERROR"
        body = resp.text or ""
        result["detail"] = body[:300].replace("\n", " ")
    except requests.exceptions.Timeout:
        result["outcome"] = "TIMEOUT"
        result["detail"] = f"sem resposta em {timeout}s"
    except requests.exceptions.RequestException as exc:
        result["outcome"] = "CONN_ERROR"
        result["detail"] = str(exc)[:300]
    return result


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Agente de acesso à API de Chargebacks")
    parser.add_argument("--base-url", default=os.getenv("BASE_URL", DEFAULT_BASE_URL))
    parser.add_argument("--pv", help="valor para o path param {pv}")
    parser.add_argument("--chargeback-id", dest="chargeBackId",
                        help="valor para o path param {chargeBackId}")
    parser.add_argument("--matriz", help="valor para o path param {matriz}")
    parser.add_argument("--only", action="append", default=[],
                        help="roda apenas o(s) endpoint(s) com este nome (pode repetir)")
    parser.add_argument("--timeout", type=float, default=15.0)
    parser.add_argument("--dry-run", action="store_true",
                        help="apenas monta as URLs, não faz requisições")
    parser.add_argument("--json", action="store_true", help="saída em JSON")
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    params = {
        "pv": args.pv,
        "chargeBackId": args.chargeBackId,
        "matriz": args.matriz,
    }
    params = {k: v for k, v in params.items() if v is not None}

    session = build_session(args.timeout)
    targets = ENDPOINTS
    if args.only:
        wanted = set(args.only)
        targets = [e for e in ENDPOINTS if e.name in wanted]
        if not targets:
            print(f"Nenhum endpoint com nome em {sorted(wanted)}", file=sys.stderr)
            return 2

    if not args.dry_run and "x-api-key" not in session.headers \
            and "Authorization" not in session.headers:
        print("Aviso: sem CB_API_KEY nem CB_BEARER_TOKEN definidos — "
              "espere 401/403.\n", file=sys.stderr)

    results = [call(session, args.base_url, ep, params, args.dry_run) for ep in targets]

    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        print_table(results)

    # exit code != 0 se algum endpoint que foi efetivamente chamado falhou
    failed = any(r["outcome"] in {"CONN_ERROR", "TIMEOUT"} for r in results)
    return 1 if failed else 0


def print_table(results: list[dict]) -> None:
    name_w = max((len(r["name"]) for r in results), default=4)
    print(f"{'ENDPOINT':<{name_w}}  {'MÉT':<4} {'STATUS':<7} {'OUTCOME':<17} DETALHE")
    print("-" * (name_w + 45))
    for r in results:
        status = str(r["status"] or "-")
        lat = f" {r['latency_ms']}ms" if r["latency_ms"] is not None else ""
        print(f"{r['name']:<{name_w}}  {r['method']:<4} {status:<7} "
              f"{r['outcome']:<17} {r['detail']}{lat}")


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
