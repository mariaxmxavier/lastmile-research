# Programa de recompensas

**Recomendação para decisão** — testar em S05 um adicional por entrega iFood elegível, direcionado por praça e faixa horária publicadas com antecedência. A hipótese é que o entregador consiga escolher o turno sabendo quais entregas contam e depois conferir o repasse. A operação ainda precisa demonstrar que consegue cumprir essa promessa.

Em [S01](scenarios.md), valem os pagamentos convencionais do iFood, sem adicional nem funcionalidades do LastMile. S05 reúne o adicional, os níveis Silver, Gold e Platinum, a comparação de ganhos, os relatos colaborativos e a extração assistida por IA. A comparação avalia o conjunto. Mesmo que a retenção melhore, não será possível atribuir a mudança ao adicional isoladamente.

## Escolha da política

| Política considerada | Vantagem | Risco decisivo | Decisão proposta |
| --- | --- | --- | --- |
| Adicional fixo por entrega elegível em toda a operação do piloto | Fácil de explicar e conferir ao longo do turno. | Pode remunerar muitas entregas que já ocorreriam, inclusive onde há oferta suficiente. | Deixar fora do piloto inicial. |
| Adicional direcionado às entregas elegíveis em praças e horários anunciados | Permite limitar a exposição e investigar uma necessidade local documentada. | Regras de fronteira podem gerar disputas ou simplesmente deslocar entregas entre horários. | Única política recomendada para S05, sujeita à validação dos registros e do orçamento. |

A seleção ocorre antes do piloto. Não há garantia de renda por turno. Se faltarem dados locais para justificar o direcionamento, adiar a oferta e revisar a decisão.

A [pesquisa sobre escolha de plataforma](../last30days/briefs/Q03-platform-selection/evidence.csv) registra condições promocionais da 99Food, oferta localizada da Keeta e metas da Rappi. O [levantamento de perdas, caso P03](../last30days/briefs/02-perdas-dos-entregadores/report.md) descreve o +Entregas do iFood e uma disputa de bônus na 99Food. São exemplos de regras e de uma contestação. Não demonstram quanto os entregadores receberam em média nem qual política aumenta a retenção.

## Como o entregador acompanha o adicional

1. **Antes do aceite**, mostrar nível atual, vigência, praça, faixa horária, adicional aplicável, condições de conclusão e prazo de crédito. Propor que o local de retirada e o horário do aceite definam o enquadramento. Publicar também como tratar cancelamentos e entregas agrupadas.
2. **Na conclusão**, vincular a entrega confirmada à versão da regra exibida no aceite. Se o restaurante atrasar e a janela fechar durante a rota, preservar o enquadramento original. Uma divergência de registro exige revisão.
3. **No extrato**, separar pagamento convencional e adicional. A estimativa aparece antes da confirmação. O adicional devido fica pendente até a conciliação com o crédito autorizado. Mostrar atraso, motivo de recusa e caminho para contestação com revisão humana. Uma declaração do entregador continua identificada como relato.
4. **Ao atingir o limite de exposição**, interromper novas ofertas e honrar as condições já aceitas. Finanças precisa aprovar a reserva para esses compromissos antes da abertura.

## Progressão em avaliação

Silver, Gold e Platinum representam uma proposta de progressão. A tela deve explicar o nível atual, o que falta para avançar e quando a regra será revista. Critérios de entrada, manutenção e mudança, benefícios de cada nível e eventual relação com o adicional ainda dependem de decisão. Nenhum nível implica um valor garantido.

Testar se o reconhecimento de [relatos úteis e recentes](collaborative-intelligence.md) faz sentido para a progressão. Contribuir é opcional. Preservar o adicional de uma entrega elegível mesmo sem relato. Exigir validação da utilidade antes de reconhecer uma contribuição e permitir recurso. Excluir velocidade, volume bruto de relatos, jornadas excessivas e aceitação de pedidos incompatíveis como critérios.

## Modelo de negócio proposto

| Bloco | Hipótese para o piloto |
| --- | --- |
| Segmentos | Entregadores que escolhem turnos entre aplicativos. O iFood seria o financiador interessado em atividade recorrente. |
| Proposta de valor | O entregador pode conferir ganhos e antecipar obstáculos no destino. O iFood pode identificar onde a oferta melhora a continuidade das entregas. |
| Canais | Interface do LastMile para ofertas e extrato, com relatório do piloto para o iFood. Integração pendente. |
| Relacionamento | Consulta autônoma das regras e revisão humana de divergências. |
| Parceiros | Entregadores participantes e equipes de Operações, Pagamentos e Finanças do iFood, sujeitos a adesão. |
| Recursos | Registros autorizados de entregas e créditos, regras versionadas, relatos validados e orçamento aprovado. |
| Atividades | Publicar condições, conferir elegibilidade, conciliar créditos, resolver disputas, moderar relatos e avaliar resultados. |
| Custos | Adicionais devidos, atendimento, validação, tecnologia e operação do piloto. |
| Receitas | Sem receita própria definida para o LastMile. Eventuais pedidos adicionais precisam ser demonstrados antes de atribuir receita ao programa. |

A decisão de ampliar depende da [retenção D30 e das métricas de apoio](metrics.md), incluindo a margem de contribuição incremental após os custos atribuíveis. Receita do iFood, margem e ganho bruto do entregador são grandezas distintas. Valores, limites e viabilidade permanecem em aberto. Os [testes e critérios de parada](assumptions.md) precedem qualquer compromisso financeiro.
