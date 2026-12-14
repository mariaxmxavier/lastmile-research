# LastMile — requisitos do produto

## 1. Decisão solicitada

Aprovar a definição do LastMile e a comparação entre S01 e S05. A proposta reúne um adicional por entrega elegível no iFood, comparação de ganhos entre plataformas e orientações sobre o destino extraídas de relatos de entregadores. A aprovação nesta etapa deixa implementação, orçamento e lançamento para decisões futuras.

## 2. Problema e evidências

Ao escolher onde trabalhar, o entregador pode ter uma oferta de um aplicativo e o relato de pagamento de outro. Para comparar os dois, precisa saber quanto foi efetivamente creditado e quanto tempo ficou disponível. Já no destino, saber que a entrada de serviço fica em outra rua pode evitar uma procura demorada.

A [síntese das pesquisas Q03 a Q07](../last30days/briefs/sintese-Q03-Q07.md) documenta o uso de vários aplicativos e casos de divergência entre o endereço indicado e o ponto de entrega aceito. Os dados disponíveis deixam em aberto tanto o ganho líquido por plataforma quanto a frequência desses problemas de acesso. Por isso, o produto deve mostrar a origem de cada informação e indicar lacunas.

## 3. Objetivo e critérios de avaliação

A hipótese é que o pacote torne mais vantajoso voltar a fazer entregas pelo iFood. Para o entregador, o benefício esperado é ganhar mais por hora disponível e perder menos tempo em esperas evitáveis. Para o iFood, interessa reter entregadores com margem sustentável.

A [métrica principal](metrics.md) é a **retenção D30**. D0 marca a entrada na coorte e a alocação ao cenário. Entre todos os alocados cuja janela já terminou, contam como retidos aqueles com pelo menos uma entrega iFood concluída e verificada entre D24 e D30, inclusive. Registrar a cobertura dos dados em cada cenário.

| Pergunta | Métrica de apoio |
| --- | --- |
| O iFood ganhou espaço no turno? | Participação do iFood nas entregas verificadas de quem usa vários aplicativos |
| O tempo disponível rendeu mais? | Ganho bruto por hora disponível, sem contar duas vezes os períodos simultâneos |
| O pacote se sustenta? | Margem de contribuição incremental, considerando o adicional e os custos variáveis do serviço |
| A orientação ajudou outra pessoa? | Relatos úteis validados por confirmação posterior e ainda atuais |
| O entregador perdeu menos tempo? | Tempo improdutivo em espera, acesso, suporte e devolução, sem sobreposição |

As linhas de base e metas permanecem em aberto. A avaliação também deve acompanhar fraudes, estornos, contestações, incidentes de privacidade, orientações ausentes ou vencidas e incentivos à condução insegura.

## 4. Público prioritário

Entregadores do iFood que usam vários aplicativos ou avaliam mudar de plataforma ou horário. O recorte inicial deve permitir acompanhar a atividade ao longo da janela de avaliação com registros autorizados. A praça e o recrutamento ainda precisam ser definidos.

## 5. Proposta de valor

| Aspecto | Perspectiva do entregador |
| --- | --- |
| Para quem | Quem distribui o tempo de trabalho entre aplicativos. |
| Motivação | Escolher um turno que compense e concluir entregas com menos incerteza. |
| Situação atual | É difícil conciliar ofertas, extratos e lembranças de entregas anteriores. |
| Como o produto ajuda | Reúne ganhos por faixa de horário, regras do adicional e orientações recentes sobre o destino. |
| Resultado esperado | Poder explicar a escolha do turno, conferir o crédito e identificar onde entregar. |
| Alternativas | Planilhas, grupos de conversa e telas de cada aplicativo exigem conferir separadamente a origem e a atualidade dos dados. |

**O LastMile ajuda o entregador a escolher o turno com base no que já recebeu, conferir o extra do iFood e aproveitar o que outros entregadores aprenderam no destino.**

## 6. Experiência e requisitos do pacote S05

1. **Antes do turno**, comparar ganhos brutos por plataforma e faixa de horário. Separar ofertas, valores relatados e créditos verificados. Mostrar a cobertura dos registros e sinalizar quando falta tempo disponível para comparar ganhos por hora.
2. **Ao consultar o programa**, ver o nível Silver, Gold ou Platinum, o período, o progresso e os critérios de elegibilidade. O [programa de recompensas](reward-program.md) deve considerar entregas verificadas e a qualidade das contribuições voluntárias. Velocidade e volume bruto de relatos ficam fora dos critérios.
3. **Ao conferir o pagamento**, identificar por entrega o valor adicional separado do pagamento convencional. Distinguir estimativa, aprovação, pagamento, estorno e contestação. Explicar a decisão e oferecer revisão humana.
4. **Com o veículo parado**, consultar ou corrigir orientações recentes sobre entrada, portaria e ponto de entrega. O entregador pode relatar esperas, incidentes, instruções e pagamentos por plataforma e horário.
5. **Ao enviar um relato**, revisar os campos sugeridos pela IA. Preservar a fonte, a data, a confiança e as divergências. A [validação](collaborative-intelligence.md) exige confirmação humana, distingue extração de verificação e permite corrigir ou retirar informação vencida. Remover dados pessoais e códigos de acesso antes de guardar o relato. Restringir o acesso ao texto original sanitizado.

## 7. Dados e decisões pendentes

O escopo usa somente as [12 variáveis](variables.md) e mantém a [procedência dos dados](datasets.md). Separar observações de dados sintéticos e relatos de registros verificados. Usar extratos fornecidos com consentimento e registros próprios autorizados, sem presumir acesso a APIs privadas.

A recomendação para S05 é direcionar o adicional por praça e faixa horária anunciadas. Ainda é preciso definir as regras de progressão, as entregas elegíveis, o valor do extra, o orçamento e a validade das orientações. Pedidos incrementais, receita, margem, adesão e impacto na retenção permanecem hipóteses. Os critérios de parada e os testes propostos estão em [Hipóteses e lacunas](assumptions.md).

## 8. Limites da primeira avaliação

| [Cenário](scenarios.md) | Experiência |
| --- | --- |
| S01 | Pagamento convencional do iFood, sem recursos do LastMile. |
| S05 | Pacote completo descrito na seção 6. |

Usar critérios de entrada e janelas comparáveis. A comparação avalia o pacote inteiro. Ela não permite atribuir uma diferença observada ao adicional, à comparação de ganhos, aos relatos ou à IA isoladamente.

Antes de autorizar um piloto, definir a alocação, os critérios de sucesso e a margem com a área financeira. Validar os direitos de uso dos dados, a proteção da privacidade e a auditoria dos créditos. Os demais limites estão no [escopo do MVP](mvp-scope.md).
