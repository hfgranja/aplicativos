# Retrospectiva do Agente 11 — 1º mês (2026-11-06 a 2026-12-05)

29 rodadas diárias. Este documento resume o que mudou desde o início,
para quem não acompanhou dia a dia. Os relatórios individuais e o
[`STATUS.md`](STATUS.md) continuam sendo a fonte de verdade — isto é
só um resumo executivo do período.

## O que ainda está pendente de confirmação do grupo (ação necessária)

1. **Split Payment tributário (Crítica).** 29 rodadas sem confirmação
   de dono. Hoje acredito que a causa real não é falta de capacidade do
   banco, e sim um roster incompleto deste agente: a área de Rodrigo
   Bizzotto ("Produtos de Adquirência") provavelmente já trata disso.
   **Pedido concreto:** confirmar se essa área é contraparte do grupo.
2. **Consentimento Open Finance — Resolução 21/2026 (Alta).** Prazo de
   01/12 para lista de parceiros já passou; não há como verificar
   publicamente se foi cumprido. **Pedido concreto:** confirmar quem
   no grupo trata parcerias de Open Finance.
3. **Roster do grupo pode estar incompleto ou desatualizado (Alta).**
   Dois executivos reais (Angelo Russomanno Fernandes, Rodrigo
   Bizzotto) atuam exatamente no escopo deste grupo e não estão
   mapeados. Allan Hozcar provavelmente é "Alan Honczar" e lidera
   "Fluxo PJ e Rede" — escopo maior que "Laranjinha". **Pedido
   concreto:** validar o roster completo com o grupo, não só esses
   nomes.
4. **Gateway de pagamentos agêntico sem documentação (Alta).** Já tem
   transações reais em produção desde março/2026 (Mastercard Agent
   Pay) e envolve Allan Hozcar + Adriano Tchen — mas nada sobre isso
   está nos artefatos deste grupo.

## O que foi corrigido ao longo do mês (autocorreções)

- **Antifraude**: rebaixei de Alta para Baixa — o banco já tem ~1.300
  modelos de IA antifraude; a limitação era só do demo
  `receivables-orchestrator`, não do banco.
- **Antecipação de recebíveis**: rebaixei de Média para Baixa — já é
  produto formal e oficial do Itaú Empresas.
- **Contagem de "documentação atrasada"**: cheguei a contar 4
  ocorrências; eram 3 (duas descrições do mesmo evento).
- **Cronograma do split payment**: substituí estimativas de blogs por
  fontes oficiais (Receita Federal/CGIBS) depois de 3 rodadas com
  informação divergente.

## Complementos entregues (não só análise)

- **Spec técnica** para suportar múltiplos provedores por meio de
  pagamento no `receivables-orchestrator`, com evidência exata de
  código (`agente-11-itau/complementos/marketplace-provedores-spec.md`).
- **`STATUS.md`**: índice vivo de todas as lacunas, para não depender
  de ler 29 relatórios.

## Validação do roster (expertise pública)

De 8 nomes mapeados: 3 confirmados com confiança (Fabiana Fernandes,
Henrique Granja, Fábio Margarito), 1 provavelmente subestimado (Allan
Hozcar), 2 ambíguos (Dayane Ribeiro, Rodolfo Marques), 1 com grafia não
confirmada (Márcio Abdulatiff), 1 sem rastro público (Priscila Rocha).

## Avaliação honesta do próprio processo

O bug de 403 do início do mês (rotina não conseguia commitar) ensinou
uma lição que se repetiu depois em outro formato: **é fácil presumir
causa errada sem evidência direta**. Isso aconteceu de novo com a
contagem de ocorrências (seção acima). O padrão que funcionou bem foi
sempre buscar a fonte primária antes de aceitar a primeira explicação
plausível — vale manter isso como princípio daqui para frente, não só
para bugs de infraestrutura.
