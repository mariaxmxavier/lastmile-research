# Métricas do piloto LastMile

## Métrica principal — taxa de retenção D30 no iFood

A pergunta é se o entregador volta a concluir entregas pelo iFood depois de entrar no piloto. O produto combina transações e produtividade. A hipótese é que ganhos melhores por hora e menos tempo perdido favoreçam o retorno. Ainda precisamos testar se esse retorno antecipa atividade recorrente e sustentável.

Propomos o mesmo protocolo para [S01 e S05](scenarios.md). Antes do piloto, definir a janela de atividade prévia, os critérios de elegibilidade operacional, as fontes aceitas para verificação e o prazo para conciliar registros tardios.

| Elemento | Regra comum aos dois cenários |
| --- | --- |
| D0 | Dia local da entrada no piloto e da alocação ao cenário. Incluir uma única vez cada entregador elegível com entrega iFood concluída e verificada na janela anterior. A ativação independe do uso de recursos LastMile. |
| Denominador | Todos os entregadores alocados ao cenário cujo D30 já terminou na data de corte, mesmo que tenham deixado de usar o produto. Informar à parte as coortes ainda em acompanhamento. |
| Numerador | Entregadores distintos do denominador com pelo menos uma entrega iFood concluída e verificada entre D24 e D30, inclusive, pelo horário local de conclusão. Aplicar o mesmo critério operacional em ambos os cenários, independentemente de nível ou pagamento adicional. |
| Verificação | Deduplicar entregas por identificador e conferir a conclusão em registro operacional ou extrato verificável. Abertura do aplicativo, oferta, cancelamento e declaração de pagamento sem comprovação não qualificam. |

Publicar por cenário a proporção confirmada sobre a coorte completa, as contagens e as datas de acompanhamento. Se houver uma conclusão válida, o retorno está confirmado. Sem conclusão e com cobertura integral, registrar ausência de retorno na janela. Se faltar cobertura e não houver conclusão confirmada, classificar o resultado como **desconhecido**. O limite inferior considera apenas retornos confirmados e o superior inclui também os desconhecidos. Uma lacuna de dados não comprova abandono.

## Indicadores de apoio

Usar D1 a D30 para os indicadores de apoio, com a mesma data de corte e o mesmo fuso local nos dois grupos. Registrar a cobertura de cada fonte e quantos entregadores, turnos ou eventos ficaram fora de cada medida. Denominador inexistente ou igual a zero torna a taxa indisponível.

| Indicador | Definição e interpretação |
| --- | --- |
| Participação do iFood nas entregas de quem usa vários aplicativos | Identificar antes de D0 quem concluiu entregas verificadas em pelo menos duas plataformas na janela anterior. Dividir o total de entregas iFood verificadas pelo total de entregas verificadas em todas as plataformas desses entregadores, nos mesmos períodos com cobertura completa. Cada entrega conta uma vez. Informar períodos incompletos e entregadores sem entregas separadamente. Não estimar volumes de concorrentes por agregados nacionais. |
| Ganho bruto por hora disponível | Dividir os pagamentos brutos verificados pelas entregas do período, em todas as plataformas observadas, pelas horas disponíveis para trabalho dos mesmos entregadores e turnos. Incluir espera e execução da entrega, excluir pausas e unir intervalos simultâneos entre aplicativos. Incluir turnos comprovadamente sem ganho. Exigir registro de disponibilidade e cobertura financeira completa. Mostrar o adicional creditado separadamente e evitar contá-lo duas vezes. Apresentar valores autodeclarados em análise separada. O bruto antecede despesas do entregador. |
| Relatos úteis validados | Contar relatos distintos, atuais e aprovados em revisão de qualidade cuja utilidade tenha sido confirmada em campo ou por outro entregador em visita posterior. Informar também a fração sobre os relatos únicos enviados com prazo de validação encerrado, incluindo rejeitados e pendentes no denominador. Fixar prazo e validade por tipo antes da coleta. Registrar pendências à parte. Em S01, sem canal LastMile, o indicador é inaplicável. |
| Tempo improdutivo por turno | Somar minutos em espera, dificuldade de acesso, atendimento de suporte ou retorno sem entrega e dividir pelo número de turnos integralmente observados, inclusive os de duração improdutiva zero. Registrar início e fim de cada estado. Em sobreposições, atribuir cada minuto uma vez, por ordem de prioridade proposta de suporte, acesso, retorno e espera. Lacunas de registro não indicam espera. |

## Sustentabilidade e atribuição

**Margem de contribuição incremental por entregador alocado.** Em cada cenário, considerar a receita da plataforma vinculada à coorte e descontar os custos variáveis atribuíveis, incluindo repasses, adicionais, suporte e processamento dos relatos. Usar o mesmo denominador da retenção em cada grupo e comparar S05 com S01 pela diferença por entregador. Conciliar estornos e validar o escopo contábil com Finanças. Se faltarem receitas ou custos relevantes, manter a margem indeterminada. A retenção, por si só, não demonstra pedidos incrementais.

Comparar coortes contemporâneas por alocação original. Documentar o método de alocação, a composição inicial por praça e a cobertura dos registros. Se as fontes cobrirem melhor S05, repetir a leitura com fontes comuns aos dois cenários. Reportar a diferença de retenção em pontos percentuais e sua incerteza. Sem desenho que sustente inferência causal, descrever diferenças observadas. Mesmo com alocação aleatória, a comparação identifica o efeito do pacote completo. Ela não separa recompensa, comparação de ganhos, relatos e IA.

Acompanhar incidentes de privacidade, orientações ausentes ou vencidas, fraude, estornos, contestações e incentivos à condução insegura. Nunca condicionar recompensas à velocidade. Revisar esses riscos junto com a margem antes de ampliar o piloto.

Estas definições usam o [dicionário de variáveis](variables.md). Não há cálculos, valores de referência ou metas estabelecidos nesta etapa.
