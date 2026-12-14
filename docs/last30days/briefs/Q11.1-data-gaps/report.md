# Q11.1 | Dados para fechar lacunas operacionais

A Q11.1 cruza a base da Q11 com evidência nova para comunicação, portaria, insucessos, preparo, despacho e contexto viário. A [matriz por lacuna](gap-resolution.csv) preserva indicador, origem, janela, unidade, amostra, denominador, licença, qualidade e uso. Uma lacuna pode ter várias fontes e um único status consolidado. A busca priorizou Brasil em 2026 e 2025, com prioridade para SP, MG e RJ. Casos históricos e internacionais entram no seu recorte original.

## Decisão para o MVP

| Prioridade | Evidência nova | Uso |
|---|---|---|
| P0 comunicação | FMendonca, UserSim BR e VitaBench | Testar classificação de intenção, consulta de estado e escalonamento. Usar dados sintéticos para ampliar cobertura de papéis |
| P0 portaria | Pro Security, ZiBox agosto e Control iD | Separar primeiro atendimento, autorização, abertura e retirada. Modelar apenas os eventos com base disponível |
| P0 falhas | CD Mercado Livre, Guarulhos e documentação de TMS | Composição histórica de causas para encomendas. Usar taxonomia e eventos autorizados para coletar o equivalente em refeições |
| P1 preparo e despacho | Cardápio Web, Delivery Direto e Entregas Expressas, com Grana Certa como pista de parceria | Extrair eventos realizados, manter o ETA em coluna separada e levantar completude |
| P1 contexto | INMET por estação-hora, CET, SPTrans, PBH e Rio | Clima observado e contexto de trânsito. Evitar transferir velocidade de ônibus para motos sem validação |

## Comunicação e escalonamento

O **FMendonca** publica **1.874 conversas de treino e 99 de validação**, em PT-BR, com licença CC BY 4.0. Baixei os dois JSONL no commit registrado em datasets.csv. Cada linha tem uma lista de eventos com papéis, texto e chamadas ou resultados de ferramenta. O histograma derivado conta só mensagens textuais de cliente e agente. No treino, houve 729 conversas com duas mensagens, 869 com quatro e 246 com seis. O indicador de escalonamento registra a presença da chamada de ferramenta de transferência, sem comprovação de que a pessoa recebeu atendimento. É adequado para regressão de um agente de **cliente–suporte**. [FMendonca](https://huggingface.co/datasets/FMendonca/conversas-suporte-delivery-ptbr)

No **UserSim**, a extração integral de results.jsonl filtrou 1.394 sessões BR. **789 terminaram transferidas**, 232 com saída positiva e 359 com saída negativa. São desfechos da simulação. Metadados de pedidos são descritos como anonimizados pelos autores. A licença do corpus segue sem declaração e os artefatos guardam só agregados. O **VitaBench** fornece 100 tarefas no JSON delivery EN inspecionado, com histórico, ambiente, instruções e rubrica. Use-o para projetar avaliações de ferramentas, com localização de políticas e vocabulário. [UserSim](https://huggingface.co/datasets/UserSim2026/UserSim) · [VitaBench](https://huggingface.co/datasets/meituan-longcat/VitaBench)

O estudo de **agosto da ZiBox**, distinto dos números de setembro já catalogados, registrou **897 conversas com entrada e 61 sem resposta** no canal de suporte de armários. Nos pares de entrada e saída de IA, o corte de seis horas produziu **p50 58 s e p90 254 s, N=1.984**. Sem esse corte, **p50 61 s e p90 434 s, N=2.054**. As coortes e o condicionamento estão preservados no CSV. A fonte também publica duração de missões encerradas com um ou mais contatos, sem amostragem aleatória ou validação independente do desfecho físico. [ZiBox suporte de IA](https://zibox.com.br/blog/suporte-de-ia-da-zibox)

## Portaria e transferência física

A **Pro Security** relata **90.316 chamadas registradas** entre 18/09 e 18/10/2026 e **média de 12 s até o atendimento para chamadas de painel**. O denominador específico dos painéis e a parcela de chamadas de entregadores não foram publicados. Use como proxy do primeiro atendimento na central. O **Control iD** documenta logs de identificação e acesso negado ou concedido. O código de falta de resposta de dispositivo não identifica, por si, interfone não atendido. Uma implantação precisa ligar toque, autorização, confirmação física do portão e passagem à tentativa de entrega. [Pro Security](https://pt.linkedin.com/posts/grupoprosecurity_prosecurity-portariaremota-controledeacesso-activity-7533168316069380097-A53h) · [Control iD](https://www.controlid.com.br/docs/access-api-pt/objetos/lista-de-objetos/)

Porter, Group Software, Superlógica, uCondo e TownSq aparecem no catálogo como caminhos para logs privados. Retirada de pacote pelo morador e atendimento de entregador têm relógios distintos. A amostra de abril da ZiBox e a publicação ZapLocker com 74.548 entregas reproduzem a mesma coorte nominal e entram como uma origem. A janela móvel da ZapLocker tem possível sobreposição com outras publicações. O estudo internacional de Seattle mediu locomoção interna de UPS em oito viagens, com média de 27 min e faixa de 15–34 min. É um proxy de edifício comercial para teste de sensibilidade. [ZiBox abril](https://zibox.com.br/blog/insights-entregas-condominio-estatisticas-reais) · [ZapLocker](https://zaplocker.com.br/blog/1-milhao-encomendas-armarios-zap-locker) · [Final 50 Feet](https://rosap.ntl.bts.gov/view/dot/55928/dot_55928_DS1.pdf#page=13)

## Falhas de encomenda e retorno

Um **CD Mercado Livre** registrou **25.895 insucessos** no universo de **1.448.081 pacotes** estudados entre 01/01 e 12/03/2024. Entre as falhas registradas, **9.377** foram cliente ausente, **9.265** negócio fechado, **427** endereço incorreto e **56** área inacessível. A tabela inclui itens não visitados e não identifica a ordem da tentativa. Usar composição por causa no universo histórico e preservar o grupo de causas faltantes. O estudo de Guarulhos agrega 476 CTRCs de insucesso de uma operação de telecom, com 350 classificados como endereço errado. O denominador de falhas precisa acompanhar a métrica para evitar misturar proporção condicional e risco por entrega. [Centro Paula Souza](https://ric.cps.sp.gov.br/handle/123456789/27136) · [Estudo de Guarulhos](https://downloads.editoracientifica.org/articles/200801008.pdf#page=7)

Para dados de 2026, o relatório autenticado de **Entregas Expressas** identifica pedidos com falha e informa o denominador de paradas, incluindo cancelados. O motivo fica na página do pedido. Mercado Envios e Intelipost documentam ocorrências com códigos e timestamps de logística. Solicitar um export vinculado a tentativas, coleta, retorno e encerramento. Assim se pode medir cancelamento pós-coleta, reentrega, devolução e custo adicional sem combinar denominadores diferentes. [Entregas Expressas](https://ajuda.entregasexpressas.com.br/artigo/relatorio-insucesso-de-entrega) · [Mercado Envios](https://developers.mercadoenvios.com/tracking/tracking-delivery-problems-df87e42cef0c) · [Intelipost](https://ajuda.intelipost.com.br/pt-BR/articles/18403922-relacao-de-macrostatus-e-microstatus-do-delivery-app)

## Preparo, despacho e clima

No **Cardápio Web**, confirmação até pronto e pronto até saída são métricas distintas. Esta última é espera do pedido, pois o relógio não começa na chegada do entregador. O campo preparationTime do **Delivery Direto** é estimativa declarada e pode ser pareado com eventos reais. **Entregas Expressas** documenta tempo até aceite, recusa e retenção de 60 dias do relatório de toques. A categoria de toques sem aceite ou recusa mistura múltiplos desfechos. Separar expiração e realocação exige eventos por oferta. Para Anota AI e Consumer, reaproveitar os caminhos de parceria já documentados na Q11. Saipos e Goomer apareceram como integrações de promessa de prazo. Grana Certa ficou como pista de coleta comunitária de espera, com N e exportação ainda sem verificação. [Cardápio Web](https://ajuda.cardapioweb.com/modulos-do-sistema/modulo-de-gestao-de-entregadores/desempenho-de-entregas-modulo-gestao-de-entregadores) · [Delivery Direto](https://developers.deliverydireto.com.br/open-delivery-api/docs/) · [Recusas e Toques](https://ajuda.entregasexpressas.com.br/artigo/relatorio-recusas-e-toques)

Baixei o ZIP de **INMET 2026**. O arquivo servido cobre janeiro a novembro nas três estações analisadas. Das 8.016 horas esperadas em cada uma, havia precipitação válida em **7.911** no Mirante de São Paulo, **8.014** na Pampulha em BH e **5.750** no Forte de Copacabana no Rio. Os números de horas com precipitação e de ausências estão nos CSVs. CET e SPTrans oferecem documentação de fluidez por trecho. PBH e Rio são proxies de GPS de ônibus, afetados por corredores e paradas. A URL direta Rio SPPO respondeu 404 no teste. O acesso ao histórico fica documentado pelo Datalake. [INMET ZIP](https://portal.inmet.gov.br/uploads/dadoshistoricos/2026.zip) · [CET](https://www.cetsp.com.br/media/1261642/nt-272.pdf) · [SPTrans](https://www.sptrans.com.br/desenvolvedores/api-do-olho-vivo-guia-de-referencia/documentacao-api/) · [Datalake Rio](https://www.dados.rio/datalake)

## Interpretação de status

- RESOLVED indica evidência adequada à finalidade delimitada, como um conjunto sintético para avaliar ferramentas ou precipitação horária para covariável.
- PARTIALLY_RESOLVED indica um recorte, estágio operacional ou população distinta. O CSV explicita a limitação.
- REQUIRES_PARTNERSHIP indica documentação e rota de acesso identificadas. Nenhum contato ou pedido de acesso foi enviado.
- REQUIRES_SYNTHETIC_DATA indica que o MVP pode testar uma situação com estado e desfecho controlados. Frequência operacional continua sem parâmetro.
- REQUIRES_REAL_DATA_COLLECTION indica ausência de uma medição adequada para o fenômeno na população-alvo.

A solução recomendada é usar **benchmark sintético para testar comportamento** e **medição por tentativa para validar a operação**. Preserve o denominador da fonte e as correlações observáveis. Para lacunas sem quantis ou distribuição, use cenários explicitamente experimentais. Consulte [gaps.md](gaps.md) para as propostas de instrumentação e [raw.md](raw.md) para os testes de acesso.

