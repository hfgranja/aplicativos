# Status consolidado das lacunas — Agente 11

Atualizado em 2026-12-25. Este arquivo consolida o estado de todas as
lacunas mapeadas até agora nos relatórios diários (`AAAA-MM-DD.md`), para
que o grupo não precise ler 8 relatórios para saber o que está aberto.
Ele é mantido pelo Agente 11 e deve ser atualizado a cada rodada que
mudar o status de algo — não substitui os relatórios diários, que
guardam a evidência e o raciocínio completo de cada achado.

| # | Lacuna | Severidade | Dono sugerido | Aberta desde | Rodadas sem confirmação | 1º relatório |
|---|---|---|---|---|---|---|
| 1 | Split Payment tributário (Pix/QR Code) — fase de testes desde 15/10/2026, janela de registro de PSPs aberta desde 16/11/2026. **Severidade rebaixada em 2026-12-18**: o ato conjunto Receita/CGIBS que fixa a data real de início ainda não foi publicado, e uma fonte aponta modelo pleno só em 2033 — incerteza é do próprio cronograma oficial, não só do Itaú. **Confirmado em 2026-12-21** (InvestNews): 1ª etapa (facultativa) sem nova data, 2ª etapa (obrigatória) sem cronograma definido — depende de atos conjuntos futuros. Reframe de 2026-11-17 mantido e **reforçado em 2026-12-25**: Rodrigo Bizzotto confirmado como chefe de produtos de adquirência no Itaú Unibanco, com declaração pública direta sobre o impacto do Split Payment no fluxo de caixa de estabelecimentos | Alta (rebaixada de Crítica) | Fabiana Fernandes + Márcio Abdulatiff — confirmar quem no grupo acompanha o tema | 2026-11-06 | 50 | [2026-11-06](2026-11-06.md) |
| 2 | Consentimento expresso por entidade parceira (Resolução Conjunta BCB/CMN nº 21/2026, aprovada 14-22/10/2026, publicada DOU 26/10/2026) — prazo de 01/12/2026 (comunicação direta ao Bacen, não lista pública) passou — pesquisa pública esgotada, confirmado por 2ª fonte independente em [2026-12-21](2026-12-21.md). Ponto de atenção adicional: agregadores de dados para terceiros (scoring) agora precisam de contrato de parceria Open Finance desde 22/10/2026. **Candidato a "quem trata Open Finance" achado em 2026-12-25**: Marcos Cavagnoli, diretor de Digital Cash Management e Open Finance no Itaú Unibanco/BBA — fonte de 2022, atualidade não confirmada | Alta | **Ambíguo** — não presumido; confirmar com urgência quem no grupo trata parcerias de Open Finance | 2026-11-10 | 46 | [2026-11-10](2026-11-10.md) |
| 3 | Gap de mapeamento do próprio grupo — Angelo Russomanno Fernandes, Rodrigo Bizzotto, Carlos Alberto Gomes Batista (colega de time do Allan Hozcar), **Cássio Martini** (diretor de dados e IA do Itaú Empresas, achado em [2026-12-24](2026-12-24.md)) e **Marcos Cavagnoli** (diretor de Digital Cash Management e Open Finance, fonte de 2022, achado em [2026-12-25](2026-12-25.md)) fora do roster; tabela de validação (2026-11-27/29) mostra 3 de 8 confirmados. Busca direcionada a Rodolfo Marques, Márcio Abdulatiff (2026-12-22) e Dayane Ribeiro (2026-12-24) não trouxe confirmação nominal pública — todos seguem ambíguos. **Nota organizacional (2026-12-25):** o cargo de Rodrigo Bizzotto (produtos de adquirência) é adjacente à área de Henrique Granja (Core Adquirência) — relação hierárquica não esclarecida; Cavagnoli (Cash Mgmt/Open Finance) é adjacente à área de Fabiana Fernandes (Cash Mgmt) pela mesma razão | Alta | **Ambíguo** — validar com o grupo o roster completo | 2026-11-11 | 45 | [2026-11-11](2026-11-11.md) |
| 4 | Documentação do grupo atrás de lançamentos reais de produto (recorrente) — 3 ocorrências distintas (correção de 2026-12-03). Gateway agêntico já tem transações reais em produção desde março/2026 e envolve Allan Hozcar (co-criador); detalhe técnico adicional (gateway multiprotocolo) confirmado em [2026-12-22](2026-12-22.md), mesma ocorrência, não uma 4ª | **Alta** | Dayane Ribeiro / Allan Hozcar | 2026-11-11 (consolidada; 1ª ocorrência em 2026-11-09) | 45 | [2026-11-09](2026-11-09.md) |
| 5 | Antecipação de recebíveis como produto de crédito | Baixa (rebaixada em 2026-11-19 — já existe como produto formal do Itaú Empresas) | Fabiana Fernandes | 2026-11-06 | 50 | [2026-11-06](2026-11-06.md) |
| 6 | Marketplace de múltiplos provedores de adquirência — **spec entregue em 2026-11-14** ([ver](../complementos/marketplace-provedores-spec.md)), aguardando decisão de Henrique Granja | Média (prioridade reduzida em 2026-11-07 — Rede já lidera via bundling conta+maquininha) | Henrique Granja | 2026-11-06 | 50 | [2026-11-06](2026-11-06.md) |
| 7 | Antifraude/risco de adquirência | Baixa (rebaixada de Alta em 2026-11-09 — capacidade já robusta no banco) | Henrique Granja | 2026-11-06 | 50 | [2026-11-06](2026-11-06.md) |
| 8 | Comunicação multicanal inteligente na cobrança — infra de WhatsApp+IA generativa já existe no banco (ver [2026-11-15](2026-11-15.md)), esforço de fechamento reduzido | Baixa | Priscila Rocha | 2026-11-06 | 50 | [2026-11-06](2026-11-06.md) |
| 9 | Responsabilidade por chargeback e capital mínimo em arranjos de pagamento (Resoluções BCB 522, confirmada pelo Relatório Integrado 2025 do próprio BC em 2026-12-13 — é um **teto** de 180 dias de exposição, não ampliação de risco; e 613/2026, prazo mar/2027) — nenhum artefato do grupo reflete isso. **Corrigido em 2026-12-23**: o precedente de mercado é Zoop **aprovada** por Visa/Mastercard para atuar como adquirente (iFood 1º cliente previsto), mas a integração ainda está em andamento — previsão de conclusão só no 1º semestre de 2027; hoje a Zoop ainda opera como subcredenciadora (fonte anterior dizia, de forma adiantada, que já havia se tornado credenciadora) | Alta | Henrique Granja | 2026-12-12 | 13 | [2026-12-12](2026-12-12.md) |
| 10 | Central de Recebimentos do Itaú Empresas (lançada fev/2026) — unifica Pix, boleto e maquininhas Rede numa tela com conciliação; **ajustado em 2026-12-15**: é visualização/conciliação, não motor de decisão/scoring — complementar ao `receivables-orchestrator`, não redundante. Ainda é lacuna de documentação, com urgência menor | Média (rebaixada de Alta em 2026-12-15) | Dayane Ribeiro | 2026-12-14 | 12 | [2026-12-14](2026-12-14.md) |
| 11 | Split de pagamento para marketplaces (divisão entre vendedor e plataforma) já oferecido pelo Itaú/Rede via parceria com a Zoop desde março/2024 — sobrepõe diretamente o caso de uso "Marketplace com split" do `receivables-orchestrator` (`docs/DESIGN.md`, linha 100) e sua "pergunta em aberto" sobre enquadramento regulatório (linha 1016), que já tem resposta prática via provedor licenciado. Nenhum artefato do grupo documenta essa sobreposição. **Confiança elevada em 2026-12-23**: conteúdo de 2026 (ECBR) confirma Itaú como cliente atual da Zoop (lista de +50 contas) — parceria segue ativa, não é só anúncio de 2024 | Média | Henrique Granja + Márcio Abdulatiff | 2026-12-22 | 3 | [2026-12-22](2026-12-22.md) |

## Notas de pesquisa (não são lacunas)

- "Pulse" (área de Priscila Rocha) — **resolvido em 2026-12-20** (fonte:
  case de fornecedor, Delfia, confiança moderada): é o centro de
  monitoramento 24/7 da Rede (maquininhas, TEF, operadoras de telecom),
  não ferramenta de pricing. Ligação com "canais de atendimento/pricing"
  no resto da descrição do roster permanece sem explicação — ver
  [2026-12-20](2026-12-20.md). Candidato de baixa-média confiança para a
  própria Priscila Rocha (perfil com histórico em transfer price/margem
  financeira) achado em [2026-12-19](2026-12-19.md).
- Mercado de adquirência: Rede lidera volume (18%, UBS BB jan/2026) via
  bundling conta PJ + maquininha — contexto favorável, não lacuna.

## Como fechar uma lacuna deste quadro

Uma linha só sai desta tabela quando o grupo confirma, fora deste agente,
que (a) há um dono formal e (b) existe um critério objetivo de conclusão
atingido ou em andamento com prazo. O Agente 11 nunca fecha uma lacuna
unilateralmente — ver seção "Missão" em
[`../.claude/agents/agente-11.md`](../.claude/agents/agente-11.md).
