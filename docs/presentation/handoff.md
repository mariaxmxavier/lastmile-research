# Handoff para a apresentação v2 — LastMile

Documento único de insumo para montar a apresentação v2. Cada slide traz o conteúdo em tópicos e os caminhos das fontes no repositório. Nenhum número aqui foi medido pelo piloto: o piloto ainda não foi executado. Dados do dataset são [SINTÉTICOS].

## Convenções

- **Confiança** segue a legenda de `docs/presentation/research-summary.md` (alta, média, baixa, não se aplica).
- **[SINTÉTICO]** marca dados gerados artificialmente, conforme `dataset/README.md`. Não representam operação real.
- **Cálculo nosso** marca valores derivados de números publicados.
- Não há estimativa de impacto de negócio (receita, margem, retenção incremental). Esses itens são hipóteses a testar no piloto, conforme `docs/product/prd.md` e `docs/product/assumptions.md`.

---

## Slide 1 — Capa

- LastMile: ajudar o entregador que trabalha em vários aplicativos a escolher o turno, conferir o adicional de cada entrega elegível no iFood e encontrar o ponto de entrega.
- Status: fase de planejamento e preparação do piloto. Sem implementação e sem cálculos financeiros nesta etapa.

Fontes: `docs/product/mvp-scope.md` (seção de abertura e "O que fica fora"), `docs/product/prd.md` (seção 1, Decisão solicitada).

---

## Slide 2 — Problema e hipótese

- Ao escolher onde trabalhar, o entregador tem a oferta de um aplicativo e o relato de pagamento de outro. Para comparar, precisa saber o que foi efetivamente creditado e quanto tempo ficou disponível.
- No destino, saber que a entrada de serviço fica em outra rua pode evitar uma procura demorada.
- Hipótese central: o pacote torna mais vantajoso voltar a fazer entregas pelo iFood. Benefício esperado para o entregador: ganhar mais por hora disponível e perder menos tempo em esperas evitáveis.
- Métrica principal: retenção D30 com entrega iFood concluída e verificada.

Fontes: `docs/product/prd.md` (seções 2 e 3), `docs/product/metrics.md`, `docs/product/value-proposition.md`.

---

## Slide 3 — Evidência de mercado

- Mercado de delivery: iFood segue líder. Prosus estimou cerca de 80% de participação nacional em outubro. Confiança: **baixa** (fontes com origem e metodologia incompatíveis). Fonte: `docs/last30days/briefs/01-mercado-brasileiro-de-delivery/365-dias/report.md`.
- Pressão de margem: EBITDA ajustado do iFood caiu de US$ 184 milhões para US$ 28 milhões no semestre encerrado em setembro, com US$ 278 milhões de investimento incremental. Confiança: **alta** no valor publicado (demonstrações da Prosus). Fonte: `docs/last30days/briefs/01-mercado-brasileiro-de-delivery/365-dias/report.md`.
- Volume: 92 milhões de pedidos em setembro, +11% ante setembro de 2025. Confiança: **alta** (comunicado da Prosus). Fonte: `docs/last30days/briefs/01-mercado-brasileiro-de-delivery/365-dias/report.md`.
- Disputa regulatória: Cade manteve investigação sobre cláusulas da 99Food; iFood acionou a Keeta. Confiança: **média**. Fonte: `docs/last30days/briefs/01-mercado-brasileiro-de-delivery/365-dias/report.md`.
- Multiapp: 32,0% dos entregadores por aplicativo declararam usar dois ou mais apps no trabalho principal no 3º trimestre de 2025 (estimativa de 278 mil no recorte). Confiança: **alta** no dado oficial SIDRA 10070, autorrelatado e ponderado. Fonte: `docs/last30days/briefs/Q03-platform-selection/report.md`.
- Motivos declarados para trabalhar por app: 26,9% dificuldade de achar outro trabalho; 26,6% remuneração maior; 26,6% flexibilidade; 14,9% complemento de renda. Confiança: **alta**. Fonte: `docs/last30days/briefs/Q03-platform-selection/report.md`.
- Não há estimativa de participação do iFood entre entregadores multiapp, nem ranking de ganho líquido entre as plataformas. Fontes: `docs/last30days/briefs/Q03-platform-selection/gaps.md`, `docs/product/competitive-analysis.md`.

Ressalva para o slide: não somar os 376 mil entregadores (PNAD 2025, inclui ocupação secundária, `docs/last30days/briefs/02-perdas-dos-entregadores/report.md`) com os 278 mil do recorte multiapp. São universos diferentes (`docs/last30days/briefs/sintese-Q03-Q07.md`, inconsistência 4).

---

## Slide 4 — Dores do entregador

- **Ganho e repasse:** promoções anunciam valor, mas o entregador precisa conferir condições e crédito. Contestações de bônus aparecem em relatos (confiança **baixa**). Fonte: `docs/last30days/briefs/02-perdas-dos-entregadores/report.md`, `docs/product/value-proposition.md`.
- **Custo de rota:** com gasolina de novembro (R$ 6,19/L em Santos; R$ 6,79/L em Curitiba) e consumo de 30 km/L, o custo é de cerca de R$ 2,06 e R$ 2,26 por 10 km; com 10 km/L, sobe para R$ 6,19 e R$ 6,79 por 10 km. Confiança: **alta** no preço (ANP), **cálculo nosso** no custo, sem manutenção e tempo. Fonte: `docs/last30days/briefs/02-perdas-dos-entregadores/report.md`, `docs/last30days/briefs/02-perdas-dos-entregadores/gasolina-municipios.csv`.
- **Espera no restaurante:** 20 a 30 minutos em relatos de São Paulo; cerca de 40 minutos em outros dois relatos. Confiança: **baixa**. Fonte: `docs/last30days/briefs/03-tempos-de-espera/report.md`.
- **Espera pelo pedido na plataforma:** mediana de 9,4 minutos até aceite nas capitais e 2,2 no interior (Mercado de Entregas, outubro). Confiança: **média-alta** (agregado publicado). Fonte: `docs/last30days/briefs/03-tempos-de-espera/report.md`.
- **Acesso ao prédio:** ponto de repasse escolhido e ponto aceito pelo app podem ser diferentes (casos em São Paulo, Fortaleza e Guarulhos). Confiança: **baixa**. Fonte: `docs/last30days/briefs/Q04-building-delivery/report.md`.
- **Informação perdida:** código digitado que o app não aceita por distância; botão de chegada que exige aproximação; devolução com pacotes pendentes no sistema. Confiança: **baixa**. Fonte: `docs/last30days/briefs/Q05-communication-failures/report.md`.
- **Suporte lento:** 40 minutos de contato sem solução em relato da 99Food; no caso de iFood, resposta pública em 17 minutos sem crédito ou correção observados. Confiança: **baixa**. Fonte: `docs/last30days/briefs/03-tempos-de-espera/report.md`, `docs/last30days/briefs/Q06-incident-resolution/report.md`.
- Cuidado na fala: são relatos individuais. Não apresentar como frequência. Fonte: `docs/last30days/briefs/sintese-Q03-Q07.md` (síntese transversal, item 2).

---

## Slide 5 — Soluções existentes

- Plataformas: iFood oferece suporte com IA (Jhow), declarado em cerca de 2 milhões de tickets por mês, tempo médio de 3 minutos. Confiança: **baixa** (declaração da empresa). Fonte: `docs/last30days/briefs/Q08-existing-solutions/report.md`.
- Ferramentas de ganho e rota: GigU (ganhos e custos), Rota Pro (tempos por etapa), GiroLucro, Gridwise, Solo, Geo2, Ridee, Guied. Cobrem partes da comparação. Fonte: `docs/last30days/briefs/Q08-existing-solutions/report.md`, `docs/product/competitive-analysis.md`.
- Histórico de espera por restaurante: Grana Certa, lançado em junho de 2026 (fato **média**; métrica **baixa**). Fonte: `docs/last30days/briefs/Q08-existing-solutions/report.md`.
- Portarias: Winker, Porter, uCondo e Condomob registram encomendas e acesso. Fonte: `docs/last30days/briefs/Q08-existing-solutions/report.md`.
- Assistentes internacionais: DoorDash (DashBuddy) e Uber (Trip Guide); disponibilidade depende do rollout. Fonte: `docs/last30days/briefs/Q08-existing-solutions/report.md`.
- Diferencial a comunicar: combinar comparação de ganhos por faixa horária, progressão de nível, relatos colaborativos e extração assistida por IA no mesmo fluxo. Hipótese, não comprovada. Fonte: `docs/product/competitive-analysis.md`, `docs/product/value-proposition.md`.

---

## Slide 6 — Proposta MVP (pacote S05)

Cinco capacidades prioritárias. Fonte da tabela: `docs/product/mvp-scope.md`.

1. **Pagamento adicional por entrega elegível:** distingue valor convencional do adicional; acompanha estimativa, aprovação, crédito ou estorno; permite contestação por entrega. Esforço alto (conciliação).
2. **Progressão Silver, Gold e Platinum:** nível, período de referência, critérios e o que falta para progredir. Regras ambíguas podem gerar expectativas indevidas.
3. **Comparador de ganhos por faixa horária:** mostra origem, período e cobertura dos dados; separa declarações de comprovantes verificados; sinaliza quando faltam dados comparáveis.
4. **Relatos colaborativos:** registro ou correção de portaria, entrada, instruções, espera, incidentes e pagamentos, com data e divergências visíveis.
5. **Extração assistida por IA:** sugere campos editáveis com fonte, data e confiança; uma pessoa confirma antes de publicar.

Regras transversais: remover dados pessoais e códigos de acesso; retirar orientações vencidas; velocidade e volume bruto de relatos ficam fora dos critérios de recompensa (`docs/product/reward-program.md`, `docs/product/prd.md` seção 6).

---

## Slide 7 — S01 versus S05

Fonte principal: `docs/product/scenarios.md`.

| Aspecto | S01 — operação convencional | S05 — LastMile completo |
|---|---|---|
| Remuneração | Pagamento convencional do iFood | Convencional mais adicional por entrega elegível, com extrato e contestação |
| Progressão | Ausente | Silver, Gold e Platinum |
| Comparador | Ausente | Ganhos por faixa horária, com origem e cobertura |
| Relatos | Sem envio ou consulta | Registro, consulta e correção |
| IA | Ausente | Rascunhos sujeitos a confirmação humana |

- População inicial igual nos dois cenários: `dataset/README.md` (S01 e S05 usam a mesma população inicial).
- Métricas: retenção D30, participação do iFood nas entregas verificadas de quem usa vários apps, ganho bruto por hora disponível, tempo improdutivo, margem de contribuição incremental. Fonte: `docs/product/metrics.md`.
- Limite a dizer em voz alta: a diferença observada seria do pacote inteiro, sem atribuir a um recurso isolado. Fonte: `docs/product/scenarios.md`, `docs/product/mvp-scope.md`.

---

## Slide 8 — Dataset entregue (SINTÉTICO)

- Versão 1.0.0, cinco grupos lógicos: evidência de mercado, atividade do entregador, conhecimento de destino, relatos e avaliação de IA. Fonte: `dataset/README.md`.
- Conteúdo estrutural: 20 entregadores, 20 sessões, 200 entregas, 200 recompensas, 30 destinos, 30 entradas, 172 referências de fonte e 1 linha de evidência. [SINTÉTICO]. Fonte: `dataset/README.md` (seção "Validation contract") e `dataset/manifest.json`.
- Arquivos principais: `dataset/market-evidence/sources.csv`, `dataset/market-evidence/evidence.csv`, `dataset/courier-activity/couriers.csv`, `dataset/courier-activity/sessions.csv`, `dataset/courier-activity/deliveries.csv`, `dataset/courier-activity/rewards.csv`, `dataset/destination-knowledge/destinations.csv`, `dataset/destination-knowledge/entrances.csv`, `dataset/courier-activity/platform-observations.csv`, `dataset/schemas.json`. Fonte: `dataset/README.md`.
- Observações de plataforma: 40 registros fictícios (`fictional_platform_a` e `fictional_platform_b`). Não identificam concorrentes reais nem renda verificada. [SINTÉTICO]. Fonte: `dataset/README.md`.
- Recompensas: regra experimental `experimental-v1`, níveis silver, gold e platinum com 0,50, 1,00 e 1,50. Não é autorização de pagamento. [SINTÉTICO]. Fonte: `dataset/README.md`.
- Validação determinística: `python scripts/validate_dataset.py` (biblioteca padrão). Suíte de testes: 71 testes passaram na última execução registrada. Fonte: `dataset/README.md`.
- Limite: as checagens verificam contratos de arquivo e invariantes. Não estabelecem qualidade de modelo, correção de relatórios ou aprovação humana. Fonte: `dataset/README.md`.

---

## Slide 9 — Avaliação

**Resultado provisório:** 13 de 20 casos passaram nas regras; 7 foram sinalizados.

- Modelo avaliado: `qwen3:8b`, local. Métrica determinística, sem modelo juiz. **Não** é o modelo que escreveu os relatos (`gpt-6-luna`).
- Extração: 9 de 10 exatas; F1 médio por campo 0,950.
- Busca (retrieval): 1 de 5 passou. Segurança: 3 de 5. Extração: 9 de 10.
- Formato de saída válido: 20 de 20.
- Ressalva: o prompt foi ajustado depois de todos os casos terem sido vistos; os casos reservados (held-out, 6 de 10) não são um teste independente.
- Os 20 casos esperados foram aprovados pelo usuário; isso não aprova o modelo.

Fonte: `docs/ai-evaluation/provisional-results.md`.

---

## Slide 10 — Limitações

- **Sem base brasileira aberta que una a mesma tentativa** (oferta, chegada, acesso, espera, comunicação, desfecho e repasse). Fonte: `docs/last30days/briefs/sintese-Q03-Q07.md`, item 1.
- **Relatos não são frequências.** Nenhum brief encontrou frequência de incidentes por tentativa. Fonte: `docs/last30days/briefs/sintese-Q03-Q07.md`, gaps transversais.
- **Inconsistências entre briefs:** janela da versão mensal de mercado (14/11 a 13/12/2026, versus 14/12/2025 a 13/12/2026 na anual); prazo de espera do Uber Envios (a ajuda indica 8 ou 8 a 10 minutos, conforme o artigo; o blog da Uber indica até 10). Fonte: `docs/last30days/briefs/sintese-Q03-Q07.md`, seção "Inconsistências entre os briefs".
- **Licenças pendentes ou restritas:** Delivery Center (uso comercial não confirmado), Meituan TSL (CC BY-NC 4.0), LaDe (conflito entre cartão e artigo), UserSim e Cebrap (licença não declarada) e artigo de Seattle (não verificado; dataset CC0 com restrição de identificação). Esclarecer antes de uso comercial. Fonte: `docs/product/datasets.md`, `docs/last30days/briefs/sintese-Q03-Q07.md`.
- **Dados do dataset são sintéticos.** Não servem para estimar ganhos, frequências ou efeitos. Fonte: `dataset/README.md`.
- **Comparação não isola efeitos.** S05 é um pacote; o desenho não separa recompensa, relatos, IA e comparador. Fonte: `docs/product/scenarios.md`.
- **Restrição de privacidade:** dados pessoais e códigos de acesso devem sair antes de qualquer compartilhamento. Fonte: `docs/product/datasets.md`, `docs/product/mvp-scope.md`.

---

## Slide 11 — Próximos passos

Fonte principal: `docs/product/assumptions.md` (testes T1 a T3) e `docs/product/mvp-scope.md` (condições para o piloto).

1. **Teste T1, reconciliação manual:** dois revisores classificam a elegibilidade de fichas fictícias sem consultar um ao outro. Avançar se reproduzirem a decisão esperada.
2. **Teste T2, escolha de turno em protótipo:** entregadores que usam mais de um app. Medir compreensão da progressão e distinção entre estimativa e crédito.
3. **Teste T3, repasse manual de orientação:** verificar se a orientação vencida ou conflitante é sinalizada antes do uso.
4. **Condições para o piloto:** publicar regras de recompensa; definir alocação, critérios de sucesso e margem com a área financeira; validar direitos de uso dos dados; auditar créditos. Fonte: `docs/product/prd.md` (seção 8), `docs/product/mvp-scope.md`.
5. **Lacunas de medição a fechar:** tempo de acesso ao prédio por modalidade (piloto cronometrado em 10 a 20 condomínios por tipo) e tentativas por plataforma. Fonte: `docs/last30days/briefs/Q11.2-final-data-discovery/gaps.md` (seção "Por variável") e `docs/last30days/briefs/Q11.2-minimal-data/gaps.md`.

Decisões fora desta etapa: orçamento, valor do adicional, regras de progressão e lançamento. Fonte: `docs/product/prd.md`, `docs/product/mvp-scope.md`.

---

## Itens que o autor da apresentação deve checar

- Citar o prazo de espera do Uber Envios como "8 a 10 minutos, conforme o artigo de ajuda" e conferir o texto literal nas páginas oficiais.
- Escolher uma única janela de mercado (usar a versão anual, conforme `docs/last30days/briefs/sintese-Q03-Q07.md`).
- Não citar participação de mercado por app como fato: as fontes não têm denominador comparável.
- No slide 9, apresentar os resultados como provisórios, com a ressalva do ajuste de prompt.
