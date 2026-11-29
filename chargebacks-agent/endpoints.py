"""Catálogo dos endpoints da API de Chargebacks.

Cada entrada descreve um endpoint do API Gateway: método HTTP, template do path
(com placeholders `{param}`) e os parâmetros de path obrigatórios.

Nenhum segredo fica aqui — autenticação é injetada em tempo de execução via
variáveis de ambiente (ver client.py).
"""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Endpoint:
    name: str
    method: str
    path: str
    path_params: tuple[str, ...] = field(default_factory=tuple)
    # Parâmetros de path que, na dúvida, são IDs/valores que o usuário fornece.


# Host base do API Gateway (stage prod). Pode ser sobrescrito por env BASE_URL.
DEFAULT_BASE_URL = "https://1y8d1fbrhh.execute-api.us-east-1.amazonaws.com"

ENDPOINTS: list[Endpoint] = [
    Endpoint(
        name="qualidade-documento",
        method="GET",
        path="/prd/v1/chargebacks/Documento/qualidade-documento/{chargeBackId}",
        path_params=("chargeBackId",),
    ),
    Endpoint(
        name="historico-matriz",
        method="GET",
        path="/prd/v1/chargebacks/Historico/matriz/{matriz}",
        path_params=("matriz",),
    ),
    Endpoint(
        name="historico-por-processo",
        method="GET",
        path="/prd/v1/chargebacks/Historico/{pv}/por-processo",
        path_params=("pv",),
    ),
    Endpoint(
        name="historico-por-transacao",
        method="GET",
        path="/prd/v1/chargebacks/Historico/{pv}/por-transacao",
        path_params=("pv",),
    ),
    Endpoint(
        name="historico-chargeback",
        method="GET",
        path="/prd/v1/chargebacks/Historico/{pv}/{chargeBackId}",
        path_params=("pv", "chargeBackId"),
    ),
    Endpoint(
        name="atualizacao-data-abertura",
        method="GET",
        path="/prd/v1/chargebacks/historico/atualizacao/data-abertura",
    ),
    Endpoint(
        name="atualizacao-matrizKey",
        method="GET",
        path="/prd/v1/chargebacks/historico/atualizacao/matrizKey",
    ),
    Endpoint(
        name="atualizacao-valor-convertido",
        method="GET",
        path="/prd/v1/chargebacks/historico/atualizacao/valor-convertido",
    ),
    Endpoint(
        name="finalizar-processo-envio-documento",
        method="POST",
        path="/prd/v2/chargebacks/Documento/{chargeBackId}/finalizar-processo-envio-documento",
        path_params=("chargeBackId",),
    ),
]
