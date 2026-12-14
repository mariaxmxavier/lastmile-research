# Perdas de renda de entregadores no Brasil

**Pergunta.** Em quais situações os entregadores perdem dinheiro ou deixam de ganhar durante uma entrega? Quais bases permitem quantificar esses prejuízos?

**Recorte.** 14/12/2025 a 13/12/2026 para problemas. Bases e pesquisa acadêmica sem corte temporal. A pesquisa anterior mostrou divergências entre dados nacionais e locais. Aqui, os mecanismos são comparados por operação, estágio e praça, e cada valor relatado permanece vinculado ao caso de origem.

## Comparação das oito plataformas

| Plataforma | Evidência recente e lacuna |
| --- | --- |
| iFood · refeições | Espera no restaurante e pressão de prazo. Os termos preveem crédito adicional em certas alterações. Curitiba/PR tem pesquisa qualitativa sobre custos. Campo Grande/MS tem testemunho institucional sobre +Entregas. [Reportagem](https://www.uol.com.br/carros/colunas/paula-gama/2026/12/11/velocidade-abaixo-do-esperado-como-apps-cobram-pressa-de-entregadores.htm) · [Curitiba](https://www.brasildefato.com.br/2026/12/07/plataformizacao-do-trabalho-leva-a-endividamento-jornadas-excessivas-e-acidentes-mostram-pesquisas-da-ufpr/) · [Campo Grande](https://www.youtube.com/watch?v=Nhnq7NdSaxM) |
| 99Food · refeições | Bloqueio alegado após cancelamento ligado à segurança e bônus contestado em outro caso. A empresa invocou requisito de aceitação. [Bloqueio](https://www.reclameaqui.com.br/99food/entregador-bloqueado-apos-rear-rota-perigosa-e-reclama-de-baixos-pagamento_HQ5dEI9EBFRcgR_v/) · [Bônus](https://www.reclameaqui.com.br/99food/entregador-da-99food-reclama-de-nao-pagamento-de-campanhas-e-bloqueio-prolongado_UwSC04G8fTZr6RdJ/) |
| Keeta · refeições | Penalização após atraso na coleta alegada em São Paulo/SP e exclusão após acionar o suporte alegada em Santos/SP. [São Paulo](https://www.reclameaqui.com.br/keeta-parceiros/entregador-penalizado-por-atraso-de-loja-e-taxa-de-espera-injusta_NZvZUAexQHdekgev/) · [Santos](https://www.reclameaqui.com.br/keeta-parceiros/exclusao-de-cadastro-impede-trabalhador-de-continuar-atuando_7TVRm9VrRd0ubdFP/) |
| Rappi · refeições e compras | Cancelamento após compras agrupadas, retorno e atraso de repasse em relato separado. Praças não confirmadas. [Cancelamento](https://www.reclameaqui.com.br/rappi/entregador-rappi-reclama-de-cancelamento-de-pedido-apos-multiplas-coletas-e-perda-de-pagamento-e-de-dinheiro-da-gasolina_dcy4VejxPmKtpRUW/) · [Repasse](https://www.reclameaqui.com.br/rappi/rappi-nao-paga-entregadores-atrasa-sempre-e-ja-faz-tres-semanas-que-nao-recebo-meu-pagamento_T7OGX8gV3f7fLg8m/) |
| Uber Envios · encomendas sob demanda | Procedimento para destinatário ausente ou sem PIN. O remetente pode pagar por uma viagem de retorno. Repasse líquido ao motorista não confirmado. Passageiros e Uber Eats ficaram fora deste produto. [Termos](https://www.uber.com/br/pt-br/legal/uber-connect-terms-and-conditions/) |
| Mercado Livre Envios Extra · encomendas | Retorno de pacote com gasto adicional alegado e repasses contestados em casos independentes. Um autor reivindicou R$ 120. [Retorno](https://www.reclameaqui.com.br/mercado-livre/entregadora-do-envios-extra-nao-recebe-pagamento-e-tem-gastos-extras-por-falha-no-sistema_pdXb-Q-Dnpa0yEV4/) · [Repasse](https://www.reclameaqui.com.br/mercado-livre/bloqueio-indevido-e-falta-de-pagamento-apos-rota-completa-no-mercado-envios-extra_WdX0ZCoqY-Xha5_4/) |
| Amazon Flex · encomendas | Valor anunciado do bloco permanece mesmo se a execução passar do previsto. Pacotes não entregues retornam ao fim do bloco. Um relato de cancelamento no Rio/RJ aparece sob empresa homônima no Reclame Aqui e carece de confirmação da Amazon. [FAQ](https://flex.amazon.com.br/faq) · [Relato](https://www.reclameaqui.com.br/amazonflex-industria-e-comercio-de-embalagens/minha-conta-amazon-flex-foi-desativada-indevidamente-por-falhas-do-app_BFkDl3rxljKmMsxD/) |
| Shopee SPX · encomendas | Relatos distintos de repasse pendente após rota e ausência de ofertas no hub de Osasco/SP. [Repasse](https://www.reclameaqui.com.br/shopee-express/reclamacao-de-entregador-parceiro-shopee-falha-no-registro-de-rotas-e-pendencia-de-pagamento_vvhlmJsZ3kfp3nJf/) · [Hub](https://www.reclameaqui.com.br/shopee/entregador-sem-receber-rotas-da-shopee-e-com-dificuldades-para-trabalhar-no-hub-spx-de-osasco_5kyFrlvjqhRVsZwB/) |

## Como quantificar

- **Desembolso.** Com km adicionais e consumo real, a ANP permite estimar combustível. Para 10 km a 30 km/L, as medianas observadas em novembro (R$ 6,19/L em Santos e R$ 6,79/L em Curitiba) resultam em cerca de R$ 2,06 e R$ 2,26. O cenário exclui manutenção e tempo. [ANP](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsan/2026/11-gasolina-etanol.csv)
- **Tempo e renda habitual.** Delivery Center permite modelar cancelamentos e intervalos operacionais. Para medir espera individual, seria necessário registrar chegada do entregador. A PNAD estimou 376 mil entregadores de plataforma em 2025, incluindo principal/secundário: 249 mil no Sudeste, 52 mil no Nordeste, 35 mil no Sul, 28 mil no Centro-Oeste e 11 mil no Norte. Células arredondadas e coeficientes de variação estão no CSV. Em tabela nacional separada e com outro universo, a renda mensal habitual real de entregadores foi de R$ 2.528 em 2025. [Delivery Center](https://www.kaggle.com/datasets/nosbielcs/brazilian-delivery-center) · [SIDRA regiões](https://apisidra.ibge.gov.br/values/t/10483/n1/1/n2/all/v/all/p/all) · [SIDRA renda](https://apisidra.ibge.gov.br/values/t/10257/n1/1/v/all/p/all/c8140/all)
- **Repasse e perda de oportunidade.** Meça separadamente oferta elegível menos valor conciliado, dias até liquidação, custo incremental e minutos adicionais. Renda líquida por hora usa repasses mais compensações ainda não incluídas menos custos, divididos pelo tempo total dedicado. O valor de uma corrida alternativa exige oferta observada ou cenário declarado. Nenhuma base pública validada liga oferta, entrega, retorno, pagamento e custo nas oito operações.

## Arquivos e cobertura

[Problemas e evidências](problemas.csv) · [Catálogo de datasets e licenças](datasets.csv) · [SIDRA renda](sidra-renda.csv) · [SIDRA regiões](sidra-regioes.csv) · [Medianas municipais de gasolina](gasolina-municipios.csv). Os sete CSVs históricos do Delivery Center foram abertos e contados, sem redistribuir os originais. O benchmark oficial da Amazon é dos EUA e tem licença não comercial. O LoggiBUD sintético foi documentado, mas as instâncias não foram recuperadas. O ZIP de microdados da PNAD expirou no teste; as tabelas do SIDRA foram obtidas. O Zenodo de Campina Grande lista PDFs, sem microdados confirmados.

A coleta automatizada do Last30Days não reteve candidatos relevantes. A síntese usa buscas suplementares. O Reddit foi parcial. Páginas de [vídeo institucional](https://www.youtube.com/watch?v=Nhnq7NdSaxM) e [guia independente](https://www.youtube.com/watch?v=7FnfDOIYbVc) foram verificadas, mas comentários do YouTube ficaram sem validação. X ficou sem publicações diretas pertinentes verificadas e TikTok bloqueou o acesso. Relatos foram classificados pelo papel do autor. A [queixa de um lojista da região do Recife](https://www.reclameaqui.com.br/99food/tiveram-descontos-abusivos-nos-meus-pedidos-cancelados-pela-plataforma_imDv8lGTnkoPm-aE/) não entra como prejuízo do entregador. Um [tópico iniciado por consumidor](https://www.reddit.com/r/golpe/comments/1q7w896/golpe_no_ifood/) só serviu como pista sobre fluxo de retorno pelo comentário autoatribuído a entregador. Não se recuperou corpus conversacional brasileiro com licença adequada confirmada. A busca incluiu GitHub, Hugging Face, Kaggle, Zenodo, Google Dataset Search, APIs e portais oficiais.

[Resultado bruto](perdas-de-renda-dos-entregadores-de-refei-es-e-encomendas-no-brasil-raw-v3.md)

## Evidências por problema


### P01 Espera na coleta e atraso atribuído ao entregador

- **Segmento** — Refeições
- **Causa documentada ou alegada** — Pedido ainda em preparo e prazos da plataforma; atribuição indevida é relato, não log auditado
- **Etapa** — Chegada à loja até retirada
- **Plataformas** — iFood; Keeta; 99Food citada no contexto de campanhas, sem incidência individual validada
- **Regiões** — Abrangência da reportagem indeterminada; evidência histórica da UFPB
- **Impacto financeiro** — Possível redução de R$/h e diferença entre espera e adicional; R$ observado não informado
- **Impacto no tempo** — Minutos de espera por coleta não disponíveis na cobertura recente
- **Recorrência observada** — Tema repetido em representação coletiva e estudo histórico; sem frequência populacional
- **Contorno** — Registrar chegada/espera pelo app quando disponível
- **Procedimentos existentes** — Termos iFood preveem possível crédito adicional em certas mudanças; não verificada regra equivalente para Keeta/99Food
- **Limitações** — Campanha comercial e compensação efetiva precisam de registros separados
- **Fontes** — [Fonte 1](https://www.uol.com.br/carros/colunas/paula-gama/2026/12/11/velocidade-abaixo-do-esperado-como-apps-cobram-pressa-de-entregadores.htm) · [Fonte 2](https://repositorio.ufpb.br/jspui/bitstream/123456789/37243/1/RafaellaLarissaGomesDaSilva_Dissert_COM_Tarjamento.pdf#page=71) · [Fonte 3](https://entregador.ifood.com.br/wp-content/uploads/2020/03/TERMOS-E-CONDICOES-DE-USO.pdf#page=9)
- **Datasets** — D03 tempos indiretos; D01 contexto


### P02 Cancelamento depois de coletar ou comprar; retorno / saldo contestado

- **Segmento** — Refeições e compras de mercado pelo app
- **Causa documentada ou alegada** — Cancelamento do cliente e devolução após rota com compras múltiplas, segundo entregador
- **Etapa** — Pós-coleta, em rota e devolução
- **Plataformas** — Rappi; regras de destino também documentadas para iFood, 99Food, Keeta
- **Regiões** — Local do relato Rappi não confirmado
- **Impacto financeiro** — Quase R$50 alegados em devolução anterior; saldo negativo e gasto de gasolina no episódio mais recente sem valor verificado
- **Impacto no tempo** — Dois mercados e três clientes; duração exata não informada
- **Recorrência observada** — Dois episódios relatados pelo mesmo trabalhador; uma fonte independente para o dano
- **Contorno** — Acionar suporte e guardar comprovante; entregador relata evitar pedidos de dois mercados
- **Procedimentos existentes** — 99Food informou orientação de ficar com pedido nas situações descritas; Keeta segue orientação no app de acordo com restaurante; destino do produto é distinto do repasse
- **Limitações** — Sem extrato e sem conciliação do saldo; sem extrapolação para outras empresas
- **Fontes** — [Fonte 1](https://www.reclameaqui.com.br/rappi/entregador-rappi-reclama-de-cancelamento-de-pedido-apos-multiplas-coletas-e-perda-de-pagamento-e-de-dinheiro-da-gasolina_dcy4VejxPmKtpRUW/) · [Fonte 2](https://www.terra.com.br/amp/noticias/cliente-cancelou-o-pedido-entregador-pode-ficar-com-a-comida-entenda%2C7ed47621f2c5223371d963b65e428308hmg06271.html) · [Fonte 3](https://www.reddit.com/r/golpe/comments/1q7w896/golpe_no_ifood/)
- **Datasets** — D02 custo de km; D03 status e tempos


### P03 Bônus não creditado ou queda do valor marginal por entrega

- **Segmento** — Refeições
- **Causa documentada ou alegada** — Campanha com requisito de aceitação (resposta da 99Food); iFood +Entregas tem componente por período e por pedido
- **Etapa** — Aceite, execução e fechamento da campanha
- **Plataformas** — 99Food; iFood
- **Regiões** — Campo Grande/MS em testemunho institucional iFood; caso 99Food sem praça confirmada
- **Impacto financeiro** — Caso 99Food sem R$ verificado; comparar oferta total do turno com repasse e custos; componente por entrega sozinho é insuficiente
- **Impacto no tempo** — Tempo até o fechamento da campanha não mensurado
- **Recorrência observada** — Um litígio de bônus 99Food; relato de entregador sobre teste do iFood e material institucional, sem prevalência
- **Contorno** — Contestação via suporte; testar modalidade em período reservado aparece no Reddit
- **Procedimentos existentes** — Revisão da elegibilidade pela 99Food; +Entregas oferece previsibilidade segundo iFood
- **Limitações** — Sem regras versionadas e log de todas as ofertas; R$62 em 2h é um teste auto-relatado e bruto, não perda
- **Fontes** — [Fonte 1](https://www.reclameaqui.com.br/99food/entregador-da-99food-reclama-de-nao-pagamento-de-campanhas-e-bloqueio-prolongado_UwSC04G8fTZr6RdJ/) · [Fonte 2](https://www1.folha.uol.com.br/mercado/2026/08/ifood-rebate-governo-e-afirma-que-entregadores-nao-recebem-menos-do-que-o-salario-minimo.shtml) · [Fonte 3](https://www.youtube.com/watch?v=Nhnq7NdSaxM) · [Fonte 4](https://www.reddit.com/r/ifood/comments/1vtrpjt/pedidos_normalizados/)
- **Datasets** — D01 referência; nenhuma base pública validada de campanhas


### P04 Bloqueio ou exclusão após incidente na rota

- **Segmento** — Refeições
- **Causa documentada ou alegada** — Cancelamento por área de risco ou após acionar suporte, segundo trabalhadores; nexo causal não auditado
- **Etapa** — Em trânsito e turnos futuros
- **Plataformas** — 99Food; Keeta
- **Regiões** — Santos/SP (Keeta); local exato do caso 99Food não validado
- **Impacto financeiro** — Receita futura potencial e não recebida por inatividade; valor não apurado
- **Impacto no tempo** — Uma semana alegada no relato 99Food; duração Keeta não confirmada
- **Recorrência observada** — Relatos independentes em duas plataformas, sem denominador
- **Contorno** — Solicitar intervenção do suporte e revisão do bloqueio
- **Procedimentos existentes** — Canal de suporte e revisão; não se verificou reversão do caso Keeta
- **Limitações** — Excluir rotas futuras de um cálculo de dinheiro efetivamente debitado; sem log para estimar efeito causal
- **Fontes** — [Fonte 1](https://www.reclameaqui.com.br/99food/entregador-bloqueado-apos-rear-rota-perigosa-e-reclama-de-baixos-pagamento_HQ5dEI9EBFRcgR_v/) · [Fonte 2](https://www.reclameaqui.com.br/keeta-parceiros/exclusao-de-cadastro-impede-trabalhador-de-continuar-atuando_7TVRm9VrRd0ubdFP/) · [Fonte 3](https://www.reclameaqui.com.br/99food/entregador-da-99food-reclama-de-nao-pagamento-de-campanhas-e-bloqueio-prolongado_UwSC04G8fTZr6RdJ/)
- **Datasets** — D01 contexto; nenhum log público de bloqueios


### P05 Repasse atrasado ou divergente após trabalho

- **Segmento** — Compras e refeições; encomendas
- **Causa documentada ou alegada** — Rappi: estorno pelo banco segundo trabalhador; Envios Extra/SPX: erro ou divergência de registro alegados; causas técnicas não auditadas
- **Etapa** — Fechamento, saque e conciliação
- **Plataformas** — Rappi; Mercado Livre Envios Extra; Shopee SPX
- **Regiões** — Praças não confirmadas nos casos de repasse
- **Impacto financeiro** — Envios Extra: R$120 reivindicados em um caso; SPX: R$580 e R$615,40 reivindicados em outro; não somar entre relatos ou tratar como perda final
- **Impacto no tempo** — Rappi: pagamento previsto em 31/07 ainda pendente em 17/08 no relato; demais tempos variam
- **Recorrência observada** — Múltiplos relatos independentes para Envios Extra e SPX; Rappi com repetição pelo mesmo autor
- **Contorno** — Suporte e envio de prints/comprovantes
- **Procedimentos existentes** — Resposta da empresa e conciliação no app quando disponíveis; regularização final não confirmada
- **Limitações** — Atraso é fluxo de caixa; perda definitiva exigiria extrato final; não confundir tarifa do consumidor com repasse
- **Fontes** — [Fonte 1](https://www.reclameaqui.com.br/rappi/rappi-nao-paga-entregadores-atrasa-sempre-e-ja-faz-tres-semanas-que-nao-recebo-meu-pagamento_T7OGX8gV3f7fLg8m/) · [Fonte 2](https://www.reclameaqui.com.br/mercado-livre/entregadora-do-envios-extra-nao-recebe-pagamento-e-tem-gastos-extras-por-falha-no-sistema_pdXb-Q-Dnpa0yEV4/) · [Fonte 3](https://www.reclameaqui.com.br/mercado-livre/bloqueio-indevido-e-falta-de-pagamento-apos-rota-completa-no-mercado-envios-extra_WdX0ZCoqY-Xha5_4/) · [Fonte 4](https://www.reclameaqui.com.br/shopee-express/motorista-parceiro-shopee-falta-de-pagamento-apos-realizacao-de-rotas-de-entrega_1xZAalvA5IbEnPfz/) · [Fonte 5](https://www.reclameaqui.com.br/shopee-express/reclamacao-de-entregador-parceiro-shopee-falha-no-registro-de-rotas-e-pendencia-de-pagamento_vvhlmJsZ3kfp3nJf/)
- **Datasets** — Nenhum extrato público; D01 contexto


### P06 Destinatário ausente ou sem PIN; segunda perna ou devolução

- **Segmento** — Encomendas
- **Causa documentada ou alegada** — Destinatário indisponível, ausência de código ou sobra de pacote
- **Etapa** — Tentativa, retorno e baixa
- **Plataformas** — Uber Envios; Amazon Flex; Mercado Livre Envios Extra (relato)
- **Regiões** — Brasil nas regras; praças não confirmadas no caso Envios Extra
- **Impacto financeiro** — Custo incremental de km; Uber prevê cobrança ao remetente na viagem de volta, repasse líquido não verificado; Flex anuncia valor fixo do bloco mesmo com estouro, não prova que toda devolução dê prejuízo
- **Impacto no tempo** — Uber orienta contato e devolução; no Flex a regra é retorno à estação ao fim do bloco e até 22h no mesmo dia
- **Recorrência observada** — Procedimento institucional em duas empresas; um relato de custo no Envios Extra
- **Contorno** — Contatar destinatário/remetente ou suporte, registrar falha e efetuar retorno via fluxo do app
- **Procedimentos existentes** — Viagem de retorno pode ser solicitada no Uber; Flex tem código de motivo e devolução na estação
- **Limitações** — Sem km de retorno, pagamentos realizados, taxa de falha ou duração real
- **Fontes** — [Fonte 1](https://help.uber.com/pt-BR/driving-and-delivering/article/-i-couldnt-deliver-the-item-in-a-flash-trip?nodeId=0eb84325-3f50-4782-90fe-c00e7b65deed) · [Fonte 2](https://www.uber.com/br/pt-br/legal/uber-connect-terms-and-conditions/) · [Fonte 3](https://flex.amazon.com.br/faq) · [Fonte 4](https://www.reclameaqui.com.br/mercado-livre/entregadora-do-envios-extra-nao-recebe-pagamento-e-tem-gastos-extras-por-falha-no-sistema_pdXb-Q-Dnpa0yEV4/)
- **Datasets** — D02 custo; D05 benchmark; D06 candidato


### P07 Ir ao hub ou ficar disponível sem iniciar bloco/rota

- **Segmento** — Encomendas
- **Causa documentada ou alegada** — Bloco cancelado na fila segundo relato; falta de oferta no hub segundo outro; atraso no check-in é mecanismo distinto previsto na FAQ
- **Etapa** — Disponibilidade e coleta no hub
- **Plataformas** — Amazon Flex; Shopee SPX
- **Regiões** — Rio de Janeiro/RJ (Taquara e Cachambi); Osasco/SP
- **Impacto financeiro** — Deslocamento e tempo potencialmente sem receita, sem valor apurado
- **Impacto no tempo** — Fila e janela perdida; na FAQ Flex, mais de cinco minutos de atraso bloqueiam check-in
- **Recorrência observada** — Um relato por operação; caso Amazon publicado em perfil do Reclame Aqui de empresa homônima, menor confiança
- **Contorno** — Solicitar rota de desistência no SPX conforme trabalhador; consultar suporte
- **Procedimentos existentes** — FAQ do Flex descreve check-in, agenda e procedimento; SPX oferece canal dedicado
- **Limitações** — Separar cancelamento atribuído ao app de atraso do motorista; sem log e sem verificação do desfecho
- **Fontes** — [Fonte 1](https://flex.amazon.com.br/faq) · [Fonte 2](https://www.reclameaqui.com.br/amazonflex-industria-e-comercio-de-embalagens/minha-conta-amazon-flex-foi-desativada-indevidamente-por-falhas-do-app_BFkDl3rxljKmMsxD/) · [Fonte 3](https://www.reclameaqui.com.br/shopee/entregador-sem-receber-rotas-da-shopee-e-com-dificuldades-para-trabalhar-no-hub-spx-de-osasco_5kyFrlvjqhRVsZwB/) · [Fonte 4](https://spx.com.br/br/driver/seja-um-motorista-parceiro.html)
- **Datasets** — D02 custo; D05 contexto logístico


### P08 Combustível, manutenção e aluguel comprimem margem

- **Segmento** — Refeições; hipótese de extensão a encomendas deve ser testada
- **Causa documentada ou alegada** — Uso de veículo próprio e custos operacionais; custo cresce com km e com tempo contratado do veículo
- **Etapa** — Ciclo completo do turno; efeito maior em retornos e rotas incompletas
- **Plataformas** — iFood diretamente no estudo de Curitiba; Amazon Flex confirma modelo com veículo próprio, sem estimativa brasileira de perda
- **Regiões** — Curitiba/PR (43 entrevistas); ANP cobre municípios em diferentes regiões
- **Impacto financeiro** — Custo por km estimável com consumo e preço; manutenção, aluguel, acidentes e indisponibilidade exigem dados adicionais
- **Impacto no tempo** — Tempo total inclui espera e retorno; custo de indisponibilidade não medido por evento
- **Recorrência observada** — Tema relatado em estudo local e cobertura acadêmica; não representa todas as praças
- **Contorno** — Uso de outros apps aparece em testemunhos; mitigação individual não teve efeito quantificado
- **Procedimentos existentes** — ANP permite estimar combustível; opção de acompanhar ganhos no app é controle, não compensação
- **Limitações** — Sem base pública unindo km, custo e receita; entrevistas locais não são incidência nacional
- **Fontes** — [Fonte 1](https://www.brasildefato.com.br/2026/12/07/plataformizacao-do-trabalho-leva-a-endividamento-jornadas-excessivas-e-acidentes-mostram-pesquisas-da-ufpr/) · [Fonte 2](https://flex.amazon.com.br/faq) · [Fonte 3](https://www.reddit.com/r/ifood/comments/1vtrpjt/pedidos_normalizados/)
- **Datasets** — D01 renda/jornada; D02 combustível; D04 contexto

