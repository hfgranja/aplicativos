# chargebacks-agent

Agente (cliente HTTP) que tenta acessar os endpoints da API de Chargebacks
(`1y8d1fbrhh.execute-api.us-east-1.amazonaws.com`, stage `prd`) e relata, para
cada um, o status HTTP, a latência e um trecho da resposta.

Serve para **validação de conectividade/integração**: conferir se as rotas estão
no ar, se a autenticação está correta e qual o formato de resposta.

## Instalação

```bash
cd chargebacks-agent
pip install -r requirements.txt
```

## Autenticação

Nunca coloque chaves no código. Defina via variável de ambiente:

```bash
export CB_API_KEY="sua-api-key"        # vira o header x-api-key (API Gateway)
# ou
export CB_BEARER_TOKEN="seu-token"     # vira Authorization: Bearer ...
```

## Uso

```bash
# monta as URLs sem chamar (confere antes de disparar)
python client.py --dry-run

# chama todos, fornecendo os parâmetros de path
python client.py --pv 123456 --chargeback-id ABC123 --matriz 000000

# chama só um endpoint
python client.py --only historico-matriz --matriz 000000

# saída em JSON (para pipeline/CI)
python client.py --dry-run --json
```

### Parâmetros de path

| Flag              | Placeholder     |
|-------------------|-----------------|
| `--pv`            | `{pv}`          |
| `--chargeback-id` | `{chargeBackId}`|
| `--matriz`        | `{matriz}`      |

Endpoints cujos parâmetros de path não forem fornecidos são marcados como
`SKIPPED_NO_PARAM` e **não** são chamados.

## Endpoints cobertos

Ver `endpoints.py`. São 9 rotas (`prd/v1` e `prd/v2`).

> Os métodos HTTP de alguns endpoints foram **inferidos** (GET para leitura,
> POST para `finalizar-processo-envio-documento`). Ajuste em `endpoints.py` se a
> documentação oficial indicar outro verbo, corpo ou query string.

## Observação

Use este agente apenas contra ambientes que você está autorizado a acessar.
