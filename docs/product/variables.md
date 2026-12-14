# Dicionário de variáveis do MVP

O MVP mantém 12 variáveis. O [mapa de fontes](datasets.md) detalha períodos, licenças e restrições. As definições abaixo indicam o que registrar quando houver evidência. Um campo sem informação permanece desconhecido, inclusive quando se trata de dinheiro ou pedidos.

## Operação e jornada

| Variável | Definição e unidade | Fonte e regra de registro |
|---|---|---|
| `platform` | Aplicativo ao qual o entregador atribui a corrida ou sessão. | Registrar a declaração e buscar confirmação em extrato ou registro autorizado do mesmo evento. Manter a atribuição em aberto quando a fonte só identificar o estabelecimento. |
| `delivery_payment` | Valor em reais atribuído a uma entrega. | Distinguir oferta, ganho declarado, lançamento observado em extrato e crédito verificado por conciliação com a entrega. Usar relatos e registros autorizados do iFood. As faixas do Mercado de Entregas servem como contexto. |
| `delivery_count` | Quantidade de entregas no período e estado operacional definidos pela fonte. | No Delivery Center e nos registros próprios, distinguir identificadores de pedido e entrega. Preservar a janela e o critério de conclusão para evitar contar atualizações de estado como novas entregas. |
| `time_slot` | Faixa de horário local da atividade observada. | Preservar fuso, limites e evento de referência. Distinguir horários publicados pelo MeuMenu, recortes disponíveis nos boletins do Mercado de Entregas e turnos declarados. Identificar faixas derivadas de horários individuais. |
| `working_time` | Duração da jornada em horas, segundo o conceito da fonte. | Distinguir tempo disponível, conectado e em entrega nos dados do iFood, Cebrap/Amobitec e sessões próprias. Ao consolidar a jornada entre aplicativos, considerar uma só vez os intervalos simultâneos da mesma categoria. |
| `distance_km` | Distância em quilômetros entre os pontos definidos pela fonte. | Registrar o trecho e o método de medição. Separar percurso de rota e distância em linha reta. Preservar as faixas do Mercado de Entregas e os registros históricos individuais do Delivery Center em suas granularidades originais. |

## Destino e contribuição do entregador

| Variável | Definição e unidade | Fonte e regra de registro |
|---|---|---|
| `destination_id` | Chave pseudônima do destino no cadastro próprio. | Versionar o vínculo com cada entrada e ponto de entrega. Distinguir correspondência confirmada em campo, candidata e ausente. Manter endereço, apartamento e códigos de acesso fora da chave. |
| `courier_report` | Relato de um entregador sobre um episódio, com a etapa e a data conhecidas. | Usar Q04–Q06, [observações de espera](../last30days/briefs/03-tempos-de-espera/observacoes.csv) e relatos próprios autorizados. Separar publicação e ocorrência, vincular relatos do mesmo episódio e distinguir a declaração original dos campos extraídos. Marcar alegações sem confirmação. |

## Recompensas e resultado econômico

| Variável | Definição e unidade | Fonte e regra de registro |
|---|---|---|
| `reward_tier` | Nível de recompensa previsto para o entregador no período — Silver, Gold ou Platinum. | DoorDash Rewards é a referência de desenho. Documentar versão e critérios do piloto antes de atribuir níveis. A referência não estabelece elegibilidade nem efeitos no Brasil. |
| `reward_per_delivery` | Recompensa experimental em reais por entrega elegível. | Valor a definir e testar no piloto. Registrar a regra de elegibilidade e distinguir o incentivo do repasse da corrida. |
| `contribution_margin` | Margem de contribuição incremental em reais após custos variáveis atribuíveis, no período definido. | Depende de receitas e custos autorizados e de definição validada pela área financeira. Faturamento, repasse ao entregador e lucro não substituem a margem. Sem estimativa nesta etapa. |
| `incremental_orders` | Variação na quantidade de pedidos atribuível ao piloto, se identificável. | Exige pedidos elegíveis, janela de observação e desenho que estime o que ocorreria sem a intervenção. Retenção ou adesão às recompensas, isoladamente, não demonstram incremento. |

## Leitura dos resultados

Na comparação entre S01 e S05, a margem e os pedidos incrementais são resultados a avaliar. Usá-los como premissas observadas anteciparia a conclusão do piloto. Retenção em D30, participação por plataforma, ganho por hora, relatos úteis e tempo improdutivo ficam entre as métricas derivadas, fora da lista de variáveis independentes.
