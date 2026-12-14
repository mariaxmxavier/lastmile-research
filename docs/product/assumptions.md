# Hipóteses e critérios de parada

**Decisão imediata** — verificar se o entregador consegue prever e conferir o adicional sem mudar sua conduta de forma insegura. Se a equipe não conseguir reproduzir a decisão de pagamento, interromper a preparação do piloto pago.

## Red team da proposta

A ordem considera o impacto de uma falha, a plausibilidade do risco e o custo de obter evidência. É uma priorização qualitativa. Os testes abaixo estão planejados e os critérios são propostas para aprovação antes da coleta.

| Prioridade e hipótese | Melhor argumento a favor | A hipótese falha se… | Evidência mais barata a buscar nesta semana | Critério de parada ou mudança |
| --- | --- | --- | --- | --- |
| 1. O adicional é auditável | Uma regra registrada no aceite permite reconstruir o direito ao adicional mesmo com atraso na retirada. | O evento de entrega não puder ser vinculado à regra e ao crédito. | T1. Conferência independente por Operações e Pagamentos. | Bloquear a oferta se qualquer caso ficar sem explicação ou se faltar acesso autorizado para conferir o crédito. |
| 2. Os níveis orientam uma escolha segura | A oferta visível antes do aceite pode reduzir a incerteza sobre o turno. | O entregador interpretar uma estimativa como dinheiro disponível ou acreditar que precisa correr para preservar o nível. | T2. Observar decisões diante de uma janela que está terminando. | Suspender a regra diante de qualquer incentivo à pressa ou à extensão forçada da jornada. Refazer o extrato se houver confusão entre pendente e creditado. |
| 3. O relato ajuda a próxima entrega | Quem já passou pelo destino pode esclarecer uma dificuldade específica de acesso. | A informação chegar vencida, expuser alguém ou induzir uma ação incorreta. | T3. Repassar uma orientação a outro participante e observar sua decisão. | Bloquear a publicação diante de dado pessoal, código de acesso ou instrução insegura. Rever a validação se o conflito passar como fato. |
| 4. O pacote gera atividade adicional sustentável | Um turno previsível e menos espera podem favorecer o retorno ao iFood. | A recompensa apenas deslocar pedidos de horário ou pagar por atividade que já ocorreria. | Revisar com Finanças e Operações se há registros comparáveis dentro e fora da janela e custos atribuíveis identificáveis. | Adiar o piloto sem limite de exposição e plano de mensuração aprovados. Não ampliar se o ganho de retenção ou a margem incremental não atenderem aos mínimos previamente acordados. |

## Testes baratos antes do piloto

**T1 · Reconciliação manual.** Entregar a dois revisores a mesma regra e fichas fictícias de entrega concluída, atraso na retirada, cancelamento, duplicidade e crédito ausente. Cada revisor classifica a elegibilidade e o estado do repasse sem consultar o outro. Registrar divergências e justificativas. Avançar quando ambos reproduzirem a decisão esperada em todos os casos e detectarem o crédito ausente. Em seguida, confirmar em amostra autorizada que os vínculos existem nos registros reais. Fichas fictícias só testam a lógica.

**T2 · Escolha de turno em protótipo.** Convidar entregadores que usam mais de um aplicativo a escolher uma oferta, explicar a progressão Silver, Gold e Platinum, decidir como agir se a retirada atrasar e contestar um crédito ausente. Registrar acertos sem ajuda e decisões inseguras. Para avançar, cada participante deve distinguir estimativa, adicional devido e crédito confirmado, encontrar o recurso e reconhecer que o atraso não exige acelerar. Se alguém falhar, revisar e repetir com novos participantes. A tarefa mede compreensão, sem demonstrar retenção.

**T3 · Repasse manual entre entregadores.** Em uma simulação com destinos fictícios, oferecer a opção de registrar uma orientação. Mostrar a outro participante o texto estruturado e confirmado, depois uma versão vencida e outra contraditória. Registrar contribuições espontâneas, decisões corretas e pedidos de confirmação. Avançar se houver ao menos um repasse voluntário útil e todos os casos vencidos ou conflitantes forem sinalizados antes do uso. Sem contribuição espontânea, rever o esforço de registro. A frequência de uso em campo segue desconhecida.

Definir amostra, recrutamento, prazo e responsáveis antes de executar os testes. Esses critérios detectam falhas iniciais de projeto. Não estimam a incidência dos problemas na população.

## O que a evidência sustenta

- A [pesquisa de escolha entre plataformas](../last30days/briefs/Q03-platform-selection/report.md) justifica investigar decisões de turno. Um relato individual e estatísticas agregadas não permitem estimar a migração entre marcas nem comparar ganhos líquidos.
- Os [casos de acesso ao destino](../last30days/briefs/Q04-building-delivery/report.md) dão conteúdo concreto ao teste de orientação. Ainda falta observar se outra pessoa consegue usar o relato e se isso evita espera.
- O [registro de lacunas](../last30days/briefs/Q11.1-data-gaps/gaps.md) e o [inventário de dados](datasets.md) delimitam o que pode ser medido. Preservar em cada registro a origem, o período e a distinção entre observação, relato, referência internacional e simulação. Agregados de operadores independentes não representam uma plataforma específica. Conferir permissões de uso do Delivery Center e as restrições não comerciais da base Meituan antes de qualquer reutilização.

## O que só o piloto poderá esclarecer

Comparar exclusivamente [S01 e S05](scenarios.md), com critérios comuns de entrada, ativação e observação. Fixar previamente a alocação, a cobertura mínima dos registros e os limites para decisão nas [métricas](metrics.md). Medir retenção D30 com entregas verificadas. Intenção de permanecer na ocupação e ausência de registros não bastam para classificar retorno ou abandono.

Verificar se a participação do iFood cresce à custa de outros horários, se o ganho bruto por hora disponível se mantém e se há pedidos incrementais sustentados por evidência. Se a cobertura for insuficiente, registrar resultado inconclusivo e não ampliar. Mesmo com dados completos, a comparação identifica diferenças do pacote inteiro, sem separar o efeito das recompensas, dos relatos, da IA ou da comparação de ganhos.

Permanecem pendentes o acesso a registros e extratos, as regras de progressão, o valor do adicional, o volume elegível, os custos operacionais, a receita atribuível, a margem incremental e o orçamento. O [programa de recompensas](reward-program.md) é uma proposta para validação.
