# Síntese consolidada das pesquisas Last30Days (Brasil, entregas por aplicativo)

Documento de apoio para a apresentação. Consolida os briefs de `docs/last30days/briefs/`: 01, 02, 03, Q03 a Q08, Q11, Q11.1, Q11.2 (pastas `Q11.2-final-data-discovery` e `Q11.2-minimal-data`) e `sintese-Q03-Q07.md`.

## Como ler este documento

- **Fonte de cada número.** Todo valor vem de um arquivo `report.md`, `gaps.md` ou `sintese-Q03-Q07.md` dos briefs, citado pelo caminho a partir de `docs/last30days/briefs/` (quando o caminho começa por `docs/`, ele é a partir da raiz do repositório). Quando o número é calculado a partir de um valor publicado, a linha diz "cálculo nosso".
- **Janela temporal.** Período dos problemas atuais: 14/12/2025 a 13/12/2026, inclusive. Estudos e bases históricas mantêm a data original.
- **Confiança.**
  - **Alta:** dado oficial, demonstração financeira ou base aberta verificada, com método declarado.
  - **Média:** fonte pública secundária, estudo com amostra declarada, ou comunicado de empresa sem metodologia completa.
  - **Baixa:** relato individual, reclamação em plataforma pública, estimativa de autor ou amostra sem denominador.
  - **Não se aplica:** itens de lacuna, sem número a validar.
- **[SINTÉTICO]** marca dados ou benchmarks gerados artificialmente. Eles não representam operação real.

## Síntese transversal

1. **Não há base brasileira aberta que una os relógios de uma entrega.** Nenhum brief encontrou dado público que ligue, para a mesma tentativa, oferta, chegada, acesso, espera, comunicação, desfecho e repasse. Fonte: `docs/last30days/briefs/sintese-Q03-Q07.md`, `Q04-building-delivery/gaps.md`, `Q11.1-data-gaps/gaps.md`.
2. **A maioria dos casos é relato individual.** Reclamações em plataformas públicas, posts em fóruns e vídeos foram usados como mecanismos e pistas, não como frequência. Fonte: `Q05-communication-failures/gaps.md`, `Q06-incident-resolution/report.md`, `03-tempos-de-espera/report.md`.
3. **Os dados de mercado são o contexto mais sólido.** Demonstrações da Prosus, SIDRA/IBGE e ANP têm método publicado. Participações de mercado de cada app não têm denominador comparável. Fonte: `01-mercado-brasileiro-de-delivery/365-dias/report.md`.
4. **A simulação depende de parâmetros experimentais.** Frequências de portaria, de cliente ausente e de falha por tentativa não têm prevalência pública brasileira. Devem ser declaradas como parâmetros experimentais e validadas com medição por tentativa. Fonte: `Q11.2-minimal-data/gaps.md`, `Q11.2-final-data-discovery/gaps.md`.
5. **Recomendação de produto.** Um assistente em rota que confirma o próximo passo, com dois fluxos piloto (acesso ao destino e cliente não localizado). É hipótese a testar. Fonte: `Q08-existing-solutions/report.md`.

---

## 01 · Mercado brasileiro de delivery de refeições

**Duas versões existem, com janelas diferentes.** A versão anual (`01-mercado-brasileiro-de-delivery/365-dias/report.md`) segue a janela de 14/12/2025 a 13/12/2026. A versão `01-mercado-brasileiro-de-delivery/report.md` declara a janela de 14/11 a 13/12/2026. Para a apresentação, use a versão anual. Ver a seção de inconsistências.

**Principais achados**
- iFood segue líder. Prosus estimou cerca de 80% de participação nacional em outubro. NeoFeed publicou cerca de 70% no país e, citando a Abrasel, 50% a 55% na capital paulista. Confiança: **baixa**. Origem, recorte e metodologia são incompatíveis entre as fontes (ver `365-dias/report.md`).
- Em São Paulo, a disputa é mais intensa. As parcelas de 99Food (25% a 30%) e Keeta (cerca de 20%) na capital constam apenas da versão de 14/11 a 13/12/2026; não apresentar como dado anual. Confiança: **baixa**. Fonte: `01-mercado-brasileiro-de-delivery/report.md`.
- Pressão sobre margens. No semestre encerrado em setembro, o EBITDA ajustado do iFood caiu de US$ 184 milhões para US$ 28 milhões, com US$ 278 milhões de investimento incremental. Confiança: **alta** no valor publicado (demonstrações da Prosus, citadas em `365-dias/report.md`).
- Crescimento de volume. Em setembro, 92 milhões de pedidos no mês, +11% ante setembro de 2025, e 28 milhões de compradores únicos. Fonte: `365-dias/report.md`. Confiança: **alta** (comunicado da Prosus).
- Expansão. Keeta entrou em São Paulo antes da janela e, em outubro, anunciou 21 novas cidades. 99Food informou mais de 200 cidades em dezembro. Confiança: **baixa** para a 99Food (declaração da empresa, cobertura geográfica e não densidade) e **média** para a Keeta (plano anunciado, com confirmação pendente cidade a cidade). Fonte: `365-dias/report.md`.
- Disputa regulatória e judicial. Cade manteve a investigação sobre cláusulas da 99Food e negou medida preventiva. Justiça paulista determinou a retirada de listagens da Pizza Hut no app da Keeta (18/11). iFood acionou a Keeta por preço predatório e incentivo à quebra de exclusividade. Confiança: **média** (cobertura jornalística e decisões públicas; a Keeta contesta). Fonte: `365-dias/report.md`.
- Inflação de referência. Em novembro, alimentação fora do domicílio acumulava 6,15% em 12 meses, ante 4,82% do IPCA geral (diferença de 1,33 p.p.). Confiança: **alta** no dado (SIDRA 7060). É contexto de consumo fora do domicílio, não de delivery. Fonte: `365-dias/indicadores-mercado.csv` e `365-dias/ipca-sidra.csv`.

**Lacunas em aberto**
- Recompra e volume após redução de cupons exigem série comparável por cidade e período. Não encontrada. Fonte: `365-dias/report.md`.
- Não há série aberta de pedidos individualizados comparável entre iFood, 99Food e Keeta. O Delivery Center (Kaggle) é referência histórica, não serve para participação em 2026. Fonte: `365-dias/report.md`.

---

## 02 · Perdas de renda dos entregadores

**Principais achados**
- Custo de combustível. Com medianas de novembro (R$ 6,19/L em Santos; R$ 6,79/L em Curitiba) e consumo de 30 km/L, o custo fica em cerca de R$ 2,06 e R$ 2,26 por 10 km (cálculo: 10 km ÷ 30 km/L × preço). Com 10 km/L, o mesmo trecho custaria R$ 6,19 e R$ 6,79. O relatório fonte escreve "entre 10 km/L e 30 km/L" sem separar os resultados. Confiança: **alta** no preço (ANP); **cálculo nosso** no custo; o cenário exclui manutenção e tempo. Fonte: `02-perdas-dos-entregadores/report.md` e `02-perdas-dos-entregadores/gasolina-municipios.csv`.
- Entregadores de plataforma. PNAD estimou 376 mil em 2025, incluindo ocupação principal e secundária. Por região: 249 mil no Sudeste, 52 mil no Nordeste, 35 mil no Sul, 28 mil no Centro-Oeste e 11 mil no Norte. Confiança: **alta** no universo, com coeficientes de variação no CSV. Fonte: `02-perdas-dos-entregadores/report.md` e `sidra-regioes.csv`.
- Renda mensal habitual real de entregadores de R$ 2.528 em 2025, em tabela nacional separada, de outro universo. Confiança: **média**. Fonte: `02-perdas-dos-entregadores/report.md` e `sidra-renda.csv`.
- Mecanismos de perda por plataforma. Espera na coleta e atraso atribuído (P01), cancelamento após coleta ou compra (P02), bônus não creditado (P03), bloqueio após incidente (P04), repasse atrasado ou divergente (P05), destinatário ausente (P06), ida ao hub sem rota (P07) e custo de veículo (P08). Confiança: **baixa**, pois são relatos e reclamações. Fonte: `02-perdas-dos-entregadores/report.md`.
- Valores reclamados (não somar entre relatos; não são perda final): Envios Extra, R$ 120 em um caso; SPX, R$ 580 e R$ 615,40 em outro; Rappi, cerca de R$ 50 em devolução anterior alegada. Confiança: **baixa**. Fonte: `02-perdas-dos-entregadores/report.md`.
- Teste de bônus. Um trabalhador relatou R$ 62 em 2 horas. É um teste autorrelatado e bruto, não perda. Confiança: **baixa**. Fonte: `02-perdas-dos-entregadores/report.md`.

**Lacunas em aberto**
- Não há base pública que una km, custo e receita. Não há extrato conciliado de repasse. Fonte: `02-perdas-dos-entregadores/report.md`.
- Tempo de espera individual exige registro de chegada do entregador. Fonte: `02-perdas-dos-entregadores/report.md`.

---

## 03 · Tempos de espera

**Principais achados**
- Restaurante. 20 a 30 minutos em relatos do criador do Grana Certa em São Paulo. Cerca de 40 minutos em relatos separados de Keeta (Osasco) e iFood (Ribeirão Preto). Confiança: **baixa** (casos repetidos em fontes distintas, mas não são média nem faixa típica). Fonte: `03-tempos-de-espera/report.md`.
- Cliente. Um entregador estimou 5 a 8 minutos por entrega no Rio e até 90 minutos em um dia. Na semana em São Paulo, 4 a 5 minutos quando houve demora, em 3 a 4 de cerca de 20 entregas. Osasco: 10 minutos com cliente não localizado. Confiança: **baixa** (experiências individuais). Fonte: `03-tempos-de-espera/report.md`.
- Portaria. Sem cronômetro validado. O fundador do Grana Certa menciona retenções de mais de 15 minutos em grandes condomínios. Confiança: **baixa**. Fonte: `03-tempos-de-espera/report.md`.
- Suporte. 40 minutos de contato sem solução em relato da 99Food em Fortaleza. Corrida aberta por mais de 3 horas, segundo o autor. Confiança: **baixa**. Fonte: `03-tempos-de-espera/report.md`.
- Espera pelo pedido na plataforma. Mercado de Entregas, outubro: mediana até um entregador aceitar 9,4 minutos nas capitais e 2,2 no interior. Confiança: **média-alta** (agregado publicado, sem microdados). Fonte: `03-tempos-de-espera/report.md`.
- Grana Certa declara 2,3 mil estabelecimentos, 200 entregadores ativos e 85 cidades em julho. São indicadores de alcance declarados, não contagem de eventos. Confiança: **baixa**. Fonte: `03-tempos-de-espera/report.md`.

**Lacunas em aberto**
- Não há base aberta com registros na janela e timestamps por tentativa que meça os quatro gargalos (restaurante, portaria, cliente, suporte). Fonte: `03-tempos-de-espera/report.md`.
- O arquivo `observacoes.csv` tem 13 linhas. Não representam 13 pessoas nem 13 entregas independentes. Fonte: `03-tempos-de-espera/report.md`.

---

## Q03 · Escolha e alternância de plataformas

**Principais achados**
- 32,0% declararam usar dois ou mais aplicativos no trabalho principal, no terceiro trimestre de 2025. Foram 68,0% com um app, 18,2% com dois e 13,8% com três ou mais. Estimativa de 278 mil no recorte. Confiança: **alta** no dado oficial (SIDRA 10070), com ressalva de que é autorrelatado, ponderado e experimental. Fonte: `Q03-platform-selection/report.md`.
- Coeficientes de variação: 7,1% no total; 12,9% na proporção de dois apps; 21,2% na de três ou mais. Fonte: `Q03-platform-selection/report.md`.
- Motivos declarados para trabalhar por app: 26,9% dificuldade de achar outro trabalho; 26,6% remuneração maior; 26,6% flexibilidade; 14,9% complemento de renda. Confiança: **alta** (SIDRA 10060/10277). Fonte: `Q03-platform-selection/report.md`.
- 70,9% realizavam o trabalho principal exclusivamente por plataforma. Confiança: **alta** (SIDRA 10277). Fonte: `Q03-platform-selection/report.md`.
- Intenção de permanência. Na pesquisa Cebrap/Amobitec com 1.500 entregadores em 2024, 75% expressaram vontade de continuar e cerca de 15% de sair. Pesquisa financiada pela associação. Confiança: **média**. Fonte: `Q03-platform-selection/report.md`.
- Recife (estudo CUT/OIT, histórico): 38 de 44 entrevistados usavam mais de um app. Confiança: **média** para o recorte histórico. Fonte: `Q03-platform-selection/report.md`.
- Exemplo de cálculo (**hipotético**, não estima nenhum app): a opção A rende R$ 17,00 líquidos/h e R$ 1,06 líquidos/km; a B, R$ 20,75/h e R$ 1,34/km. Fonte: `Q03-platform-selection/report.md`.

**Lacunas em aberto**
- Pares de apps e simultaneidade: o SIDRA não traz marca, ordem nem sobreposição. Fonte: `Q03-platform-selection/gaps.md`.
- Saída e retenção por marca: não há dia de entrada, última semana com oferta, nem data de bloqueio. Fonte: `Q03-platform-selection/gaps.md`.
- Ganho líquido comparável por hora e por km entre os oito serviços não foi localizado. Fonte: `Q03-platform-selection/gaps.md`.

---

## Q04 · Do acesso ao imóvel até a entrega

**Principais achados**
- O ponto de repasse escolhido e o ponto aceito pelo app podem ser diferentes. Casos em São Paulo (Keeta), Fortaleza (99Food, destino empresarial, cerca de 400 m entre portaria e ponto interno, segundo o entregador) e Guarulhos (Keeta, relato de consumidora: guarita externa e portaria interna). Confiança: **baixa** (relatos). Fonte: `Q04-building-delivery/report.md`.
- Cinco tempos propostos (achar a entrada, portaria, autorização, deslocamento interno, espera pelo cliente). Nenhum tem medida isolada validada no Brasil. Fonte: `Q04-building-delivery/report.md`.
- Termos Keeta: condição de 10 minutos a partir da chegada ao endereço, em caso de ausência de contato ou recebimento. É parâmetro contratual, não observação. Confiança: **alta** no texto dos termos. Fonte: `Q04-building-delivery/report.md`.
- Uber Envios, espera no destino: a central de ajuda da Uber indica 8 minutos em um artigo e de 8 a 10 minutos em outro; o blog da Uber indica até 10 minutos. Consulta em 14/12/2026 por leitura resumida das páginas, sem conferência literal. Fonte: `Q04-building-delivery/report.md` e `Q05-communication-failures/report.md`.
- Regra municipal do Rio (Lei 9.226): pequenos itens na portaria ou ponto designado, com condições para médios e grandes. Confiança: **alta** na existência da regra. Situação posterior no Recife (PL 24/2026) não confirmada. Fonte: `Q04-building-delivery/report.md`.

**Lacunas em aberto**
- Não há denominador de tentativas por plataforma, cidade, tipo de imóvel ou mercadoria. Fonte: `Q04-building-delivery/gaps.md`.
- Não há contagem de fila, tempo de cadastro ou horário do porteiro. Uma portaria 24h não garante que aceite volume com PIN. Fonte: `Q04-building-delivery/gaps.md`.
- Geocodificação (GeoSampa, CNEFE, OSM) indica candidatos e não comprova a entrada usada. Fonte: `Q04-building-delivery/gaps.md`.

---

## Q05 · Onde se perde informação na entrega

**Principais achados**
- Quem entrega pode cumprir a etapa física e continuar preso no app: código digitado que o app não aceita por distância; botão de chegada que exige aproximação do ponto marcado; devolução autorizada com pacotes ainda pendentes no sistema. Confiança: **baixa** (casos individuais). Fonte: `Q05-communication-failures/report.md`.
- Uber Envios, falta de contato: o valor de **10 minutos** citado no brief Q05 aparece no blog da Uber; a ajuda indica 8 ou 8 a 10 minutos. Fonte: `Q05-communication-failures/report.md`.
- Flex: documentação registra notificação opcional ao comprador de que a próxima parada é dele. Chamada mascarada no Flex, das 8h às 22h. Confiança: **alta** no texto da FAQ. Fonte: `Q05-communication-failures/report.md`.
- Matriz de informação: sete linhas de canal (restaurante, cliente/destinatário, portaria, plataforma, suporte e hub, entre outras). Sem integração cliente–portaria verificada nas oito plataformas. Fonte: `Q05-communication-failures/report.md`.

**Dados para pesquisa e IA**
- UserSim: 9.994 registros de simulação, 1.394 rotulados como português no arquivo. Variante brasileira, origem de snapshots e licença não verificadas. [SINTÉTICO] Fonte: `Q05-communication-failures/report.md`.
- TalkEx aumentado: conversas de fonte descrita como sintética. [SINTÉTICO] Fonte: `Q05-communication-failures/report.md`.
- MASSIVE pt-BR (enunciados breves) e CORAA (áudio, restrição NC-ND). Fonte: `sintese-Q03-Q07.md`.
- FMendonca (Q11.1) [SINTÉTICO]: 1.874 conversas de treino e 99 de validação, em PT-BR, licença CC BY 4.0. Papéis de cliente e agente; não há papel de entregador. Fonte: `Q11.1-data-gaps/report.md`.
- Nenhum corpus brasileiro licenciado liga chat entregador–cliente–loja–portaria–suporte a incidentes e desfechos. Fonte: `Q05-communication-failures/report.md`.

**Lacunas em aberto**
- Frequência e impacto por plataforma, UF, horário e tipo de prédio. Reclame Aqui, Reddit e Google Play não têm denominador de tentativas. Fonte: `Q05-communication-failures/gaps.md`.
- Dados de exposição de notificações: mensagem entregue não é mensagem lida. Fonte: `Q05-communication-failures/gaps.md`.

---

## Q06 · Resolução de incidentes

**Principais achados (tempos de casos datados, com início na postagem pública)**
- iFood: resposta pública em 17 minutos, com encaminhamento sem crédito, correção ou elegibilidade observados. Confiança: **baixa** (caso único). Fonte: `Q06-incident-resolution/report.md`.
- Envios Extra (Mercado Livre): cerca de 12 dias até a primeira resposta pública e decisão sobre a conta, com R$ 125 de rota ainda reclamados. Confiança: **baixa**. Fonte: `Q06-incident-resolution/report.md`.
- Rappi: ajuste contestado em 14 dias. Confiança: **baixa**. Fonte: `Q06-incident-resolution/report.md`.
- SPX: 16 dias até resposta pública sobre repasse. Confiança: **baixa**. Fonte: `Q06-incident-resolution/report.md`.
- Keeta (Guarulhos): suspensão alegada de 7 dias; primeira resposta pública em 03/07, após publicação em 25/06. Confiança: **baixa**. Fonte: `Q06-incident-resolution/report.md`.
- Uber Envios (Santa Rita–João Pessoa): 5 dias sem resposta interna sobre a taxa de devolução. Confiança: **baixa**. Fonte: `Q06-incident-resolution/report.md`.
- Políticas documentadas: 99Food (10 minutos de espera regulamentar), Uber (8 minutos em um artigo de ajuda; 8 a 10 em outro), Amazon Flex (contato entre 8h e 22h, retorno à estação até 22h). Confiança: **alta** no texto publicado. Fonte: `Q06-incident-resolution/report.md`.
- Quatro marcos para medir: resposta automática, primeira resposta útil, resolução e liberação para novas ofertas. Fonte: `Q06-incident-resolution/report.md`.

**Lacunas em aberto**
- Não há carimbos comparáveis de abertura, resposta automática, primeira orientação executável, decisão e encerramento. Fonte: `Q06-incident-resolution/gaps.md`.
- Não há log de tentativas por item no Extra e na SPX, nem de retorno por categoria de refeição. Fonte: `Q06-incident-resolution/gaps.md`.

---

## Q07 · Previsão de atraso, cancelamento e falha de tentativa

**Principais achados**
- Delivery Center: 368.999 pedidos e 378.843 entregas nas bases históricas. O carimbo de entrega está ausente em 349.398 pedidos, cerca de 94,7% (cálculo nosso). Não observa a primeira tentativa de forma validada. Confiança: **alta** nas contagens do arquivo; limitação de cobertura. Fonte: `Q07-delivery-failure-prediction/report.md` e `Q11-real-world-delivery-data/report.md`.
- Evidência acadêmica de previsão de insucesso em encomendas (Lim et al., estudo de Singapura com experimento randomizado). Confiança: **média** (literatura estrangeira). Fonte: `Q07-delivery-failure-prediction/report.md`.
- Protocolo de avaliação: reconstrução point-in-time, censura à direita, validação por blocos e por praça inédita, métricas PR-AUC, Brier e calibração. Fonte: `Q07-delivery-failure-prediction/report.md`.
- Nenhum modelo foi treinado neste brief. Fonte: `Q07-delivery-failure-prediction/gaps.md`.

**Lacunas em aberto**
- Verdade física e desfecho digital não coincidem. Auditar amostra consentida. Fonte: `Q07-delivery-failure-prediction/gaps.md`.
- Dados de clima e trânsito: previsão só é usável se a rodada emitida estiver disponível até o corte. Histórico de tráfego bruto de entrega não verificado. Fonte: `sintese-Q03-Q07.md`.

---

## Q08 · Soluções existentes e diferenciação

**Principais achados**
- iFood (suporte com IA, Jhow): cerca de 2 milhões de tickets por mês e tempo médio de 3 minutos, em publicação de novembro de 2026. Confiança: **baixa** (número declarado pela empresa, em publicação sem auditoria). Fonte: `Q08-existing-solutions/report.md`.
- Grana Certa: espera histórica por restaurante no iFood, lançado em junho de 2026. Sem integração direta com iFood ou Rappi, segundo entrevista de julho. Confiança: **média** para o fato do lançamento; **baixa** para a métrica. Fonte: `Q08-existing-solutions/report.md`.
- Portarias: Winker, Porter, uCondo e Condomob têm registro de encomendas e acesso. Fonte: `Q08-existing-solutions/report.md`.
- Assistentes internacionais: DoorDash (DashBuddy, rotas com retorno remunerado após temporizador) e Uber (Trip Guide). Disponibilidade depende do rollout. Fonte: `Q08-existing-solutions/report.md`.
- Apps independentes: GigU, Rota Pro, GiroLucro, Gridwise, Solo, Geo2, Ridee, Guied. Cobrem partes da comparação de ganhos e roteirização. Fonte: `Q08-existing-solutions/report.md`.
- Open source: Valhalla (MIT), OSRM (BSD-2-Clause), VROOM (BSD-2-Clause), libpostal (MIT), Fleetbase (AGPL-3.0 ou licença comercial). Fonte: `Q08-existing-solutions/report.md`.

**Recomendação (hipótese a testar)**
- Assistente em rota com dois fluxos piloto em uma operação parceira: acesso ao destino e cliente não localizado. Fonte: `Q08-existing-solutions/report.md`.

**Lacunas em aberto**
- Cobertura real por praça, plataforma e sistema operacional. Fonte: `Q08-existing-solutions/report.md`.
- A pesquisa não confirmou API pública para a conta do entregador. O piloto depende de autorização do operador e do condomínio. Fonte: `Q08-existing-solutions/report.md`.

---

## Q11 · Dados operacionais reais de delivery

**Decisão para a simulação.** Separar a calibração em três operações: refeições e entrega rápida; encomendas; condomínios. Fonte: `Q11-real-world-delivery-data/report.md`.

**Valores para a primeira calibração** (fonte: `Q11-real-world-delivery-data/report.md`, valores de novembro de 2026 salvo indicação)
- Frete de operação rápida (Mercado de Entregas): p25 R$ 7,79; p50 R$ 8,99; p75 R$ 11,97; p90 R$ 16,48. Confiança: **média-alta** (boletim público, sem microdados).
- Repasse bruto ao entregador: p25 R$ 6,55; p50 R$ 7,69; p75 R$ 9,83; p90 R$ 13,67. Mesma confiança.
- Ofertas recusadas: 36,9%. Mediana até aceite: 3,32 min. Mediana de aceite até coleta: 7,37 min. Mesma confiança.
- Distância p50 de 2,8 km. Coleta até entrega p50 de 11,31 min e p90 de 36 min. Mesma confiança.
- Preparo histórico (Delivery Center, 2021): aceite até pronto p50 13,8 min e p90 28,35 min, com 337.887 pedidos. Pronto até coleta p50 1,67 min. Confiança: **alta** no arquivo, com limitação de período (jan–abr/2021).
- Demanda e ticket: MeuMenu, 54.030 pedidos confirmados, 63 estabelecimentos, ticket mediano de R$ 50. Kardapi, ticket médio de R$ 39,26 e taxa média de R$ 1,87. Confiança: **média** (canal próprio, concentração por estabelecimento).
- Salário: Cebrap, R$ 31,33/h brutos em entrega. Mercado de Entregas, mediana de R$ 17,93/h na janela observada. Confiança: **média**; não são comparáveis, pois têm universos e definições diferentes.
- Cenário Cebrap: R$ 20/h líquidos, para 40 h por semana, quatro semanas e 20% de ociosidade. Depende de premissas dos autores. Confiança: **baixa** para uso como dado.
- Primeira tentativa (Loggi, histórico): cerca de 95% de sucesso em cerca de 6 milhões de entregas, fevereiro a abril de 2021. Confiança: **média** (estudo histórico, microdados fechados).
- Armários (ZiBox, setembro de 2026): 189.291 depósitos. Retirada em até 1h, 4h, 24h e 48h: 21,9%, 49,9%, 87,0% e 96,6%. Suporte WhatsApp: 1.899 conversas, mediana de 9 mensagens, primeira resposta com mediana de 37 s. Confiança: **média** (blog da empresa, operação própria).
- Portal iFood: 26,44 km/h em São Paulo, 27,12 km/h em Belo Horizonte e 29,63 km/h no Rio, para entregadores em rota em 2025. Confiança: **média** (dado de empresa). Fonte: `Q11-real-world-delivery-data/report.md`.
- Volumes divergentes que não devem ser misturados: Prosus, 92 milhões de pedidos em setembro de 2026 (food delivery); FY2025, mais de 120 milhões de pedidos totais em março de 2025. Fonte: `Q11-real-world-delivery-data/report.md`.

**Lacunas em aberto**
- Atribuição, aceite, espera na loja, falhas, custos reais e comunicação não têm série pública. Fonte: `Q11-real-world-delivery-data/gaps.md`.
- 99Food, Keeta, Rappi e Uber Envios não têm séries brasileiras verificáveis de ganho por hora ou de tentativa. Fonte: `Q11-real-world-delivery-data/gaps.md`.

---

## Q11.1 · Dados para fechar lacunas operacionais

**Evidência nova por prioridade** (fonte: `Q11.1-data-gaps/report.md`)
- **Comunicação (P0):** FMendonca (conversas de suporte, CC BY 4.0); UserSim BR; VitaBench. [SINTÉTICO] para FMendonca, UserSim e VitaBench. Resultados de UserSim: 1.394 sessões BR, das quais 789 terminaram transferidas. São desfechos de simulação, não de operação real. Confiança: **média**. Fonte: `Q11.1-data-gaps/report.md`.
- **Suporte de armários (ZiBox, agosto de 2026):** 897 conversas com entrada e 61 sem resposta. Tempo entre entrada e saída da IA: com corte de 6 horas, p50 de 58 s e p90 de 254 s (N=1.984); sem corte, p50 de 61 s e p90 de 434 s (N=2.054). Confiança: **média** (dado de empresa). Fonte: `Q11.1-data-gaps/report.md`.
- **Portaria (P0):** Pro Security, 90.316 chamadas registradas entre 18/09 e 18/10/2026. Média de 12 s até o atendimento em chamadas de painel. O denominador e a parcela de entregadores não foram publicados. Confiança: **baixa** para uso como proxy. Fonte: `Q11.1-data-gaps/report.md`.
- **Insucessos (P0):** CD Mercado Livre, 25.895 insucessos em 1.448.081 pacotes, de 01/01 a 12/03/2024. Causas: 9.377 cliente ausente; 9.265 negócio fechado; 427 endereço incorreto; 56 área inacessível. Taxa de 1,8% (cálculo nosso), com denominador que inclui itens não visitados. Confiança: **média**. Fonte: `Q11.1-data-gaps/report.md`.
- **Estudo de Guarulhos:** 476 CTRCs de insucesso em operação de telecom, 350 classificados como endereço errado. Confiança: **média** para composição de causas; não se generaliza para refeições. Fonte: `Q11.1-data-gaps/report.md`.
- **Clima (INMET, 2026, janeiro a novembro):** horas com precipitação válida de 7.911 em 8.016 no Mirante de São Paulo; 8.014 em 8.016 na Pampulha (BH); 5.750 em 8.016 no Forte de Copacabana (Rio). Confiança: **alta** no dado. Fonte: `Q11.1-data-gaps/report.md`.
- **Movimentação interna em edifício comercial (proxy, Seattle):** oito viagens de UPS, média de 27 min e faixa de 15 a 34 min. Confiança: **baixa** para o Brasil (proxy estrangeiro). Fonte: `Q11.1-data-gaps/report.md`.

**Status por lacuna.** A matriz `Q11.1-data-gaps/gap-resolution.csv` tem 21 IDs. Interpretação: RESOLVED (evidência adequada à finalidade delimitada), PARTIALLY_RESOLVED, REQUIRES_PARTNERSHIP, REQUIRES_SYNTHETIC_DATA, REQUIRES_REAL_DATA_COLLECTION.

**Lacunas em aberto**
- Campos mínimos para medir comunicação (G01 a G04), portaria (G07 a G11), falhas e suporte (G12 a G15), despacho e preparo (G16 a G17), contexto e custos (G18 a G21). Fonte: `Q11.1-data-gaps/gaps.md`.

---

## Q11.2 · Lacunas que bloqueiam o MVP

Pastas: `Q11.2-final-data-discovery/` e `Q11.2-minimal-data/`. Ambas têm `gaps.md`.

**Lacunas sem fonte real** (fonte: `Q11.2-final-data-discovery/gaps.md`)
- Conversa entregador–cliente, entregador–porteiro e entregador–restaurante: nenhum corpus real com os três papéis.
- Espera do entregador na loja: sem evento de chegada em nenhuma fonte. Delivery Center e Meituan registram aceite e coleta.
- Frequência por tentativa de cliente ausente, endereço incorreto, acesso negado e interfone: sem denominador público por tentativa.
- Tempo de identificação e abertura de portão: sem série pública.

**Barreiras de uso** (fonte: `Q11.2-final-data-discovery/gaps.md`)
- Meituan TSL: CC BY-NC 4.0, sem redistribuição. Uso só como referência de pesquisa.
- Delivery Center: uso comercial e redistribuição não confirmados. Usar só para análise interna.
- LaDe: cartão Apache-2.0 contra artigo CC BY-NC 4.0. Conflito a resolver com os autores.
- Seattle (Final 50 Feet e outros): licença do artigo não verificada; dataset CC0 com restrição de identificação.
- DeliveryBench: sem licença no GitHub.
- UserSim e Cebrap: licença não declarada.

**Lacunas que exigem medição de campo** (fonte: `Q11.2-minimal-data/gaps.md` e `Q11.2-final-data-discovery/gaps.md`)
- Permanência no prédio por tipo de acesso (portaria humana, interfone, armário, autorização remota). Literatura disponível é de Seattle, 2018 a 2021, com dois prédios.
- Tempo de identificação, autorização e passagem no portão, por modalidade.
- Recusa e expiração de oferta por entregador, separada de atribuição a terceiro. Mercado de Entregas dá 36,9% de recusa, sem separar expiração.
- Espera de pré-pronto, após chegada do entregador.
- Tentativa ordinal, motivo do insucesso e custo incremental por pacote.
- Chuva e trânsito por loja-hora.

**Por variável** (fonte: `Q11.2-final-data-discovery/gaps.md`)
- Distância: coberta no agregado do Mercado de Entregas, sem microdados. Microdados brasileiros são de 2021.
- Tempo de deslocamento: sem distribuição conjunta distância × tempo no Brasil.
- Remuneração: sem repasse por faixa de distância nem remuneração em insucesso ou retorno.
- Tempo de resposta do cliente: sem fonte. Tratar como parâmetro experimental declarado.
- Espera para acesso: sem fonte de espera total. Piloto cronometrado em 10 a 20 condomínios por tipo.
- Incidentes por tentativa em refeição: sem fonte.

**Cenários** (fonte: `Q11.2-minimal-data/gaps.md`) — geráveis como [SINTÉTICO], com frequência como parâmetro experimental declarado: fila de portaria, acesso negado, interfone sem resposta, portão errado, cliente ausente, falha de código, reentrega, armário lotado. Limites de 8 e 10 minutos para cliente que não responde (regra de política, não observação).

**Pendências de verificação** (fonte: `Q11.2-final-data-discovery/gaps.md`)
- Artigos lidos só pelo resumo de busca: LLM-DR, CAMO, Argo-Bench, FDE-Gym e outros.
- Valor de 5,6 minutos para locker em torre comercial de Seattle: vem de resumo, não do PDF.
- Taxa de 2% de falhas (Revista Caribeña): resumo, sem fonte citada no trecho lido.
- Licença de UserSim e Cebrap: não declarada.

---

## Inconsistências entre os briefs

1. **Janela da versão principal de mercado.** `01-mercado-brasileiro-de-delivery/report.md` declara 14/11 a 13/12/2026, enquanto a versão anual (`365-dias/report.md`) e a síntese usam 14/12/2025 a 13/12/2026. Usar a versão anual na apresentação.
2. **Prazo de espera do Uber Envios.** Os briefs divergem (8 e 10 minutos) porque usam páginas diferentes: a central de ajuda da Uber indica 8 minutos em um artigo e de 8 a 10 minutos em outro; o blog da Uber indica até 10 minutos. Consulta em 14/12/2026 por leitura resumida das páginas, sem conferência literal. Citar como "8 a 10 minutos, conforme o artigo".
3. **Volumes de pedidos da Prosus.** 92 milhões em setembro de 2026 (escopo food delivery) e mais de 120 milhões totais em 2025 (escopo total). São métricas diferentes; já anotado em `Q11-real-world-delivery-data/report.md`.
4. **Universo de entregadores.** Q02 (`02-perdas-dos-entregadores/report.md`) cita 376 mil entregadores de plataforma (PNAD 2025, incluindo ocupação secundária). Q03 (`Q03-platform-selection/report.md`) informa que esse número pertence a um universo mais amplo que os 278 mil do recorte de 32% multiapp (SIDRA 10070). Não somar nem comparar os dois como se fossem o mesmo recorte.

## Gaps transversais a registrar antes da apresentação

- Nenhum brief encontrou a frequência de incidentes por tentativa. Qualquer número de incidência deve ser apresentado como relato, não como taxa.
- Nenhuma base brasileira liga oferta, entrega, retorno, pagamento e custo nas oito operações.
- Licenças pendentes ou restritas: Delivery Center (uso comercial não confirmado), Meituan TSL (CC BY-NC 4.0), LaDe (conflito entre cartão e artigo), UserSim e Cebrap (licença não declarada). Seattle: licença do artigo não verificada e restrição de identificação de empresa ou motorista, com dataset em CC0.
- Dados de rede social: X e TikTok não foram verificados; a cobertura do Reddit foi parcial.
