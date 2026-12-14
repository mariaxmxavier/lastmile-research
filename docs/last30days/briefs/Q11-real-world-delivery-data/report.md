# Q11 | Dados operacionais reais de delivery no Brasil

Pesquisa encerrada em 14/12/2026. Prioridade para observações de 2026, depois 2025. Estudos e arquivos históricos entram com o período original. O catálogo registra a unidade, o universo e o endereço de evidência de cada linha. Campos sem divulgação ficam vazios. Valores contratuais ficam marcados como regras publicadas.

## Decisão para a simulação

Separar a calibração em três operações. Para **refeições e entrega rápida**, usar Mercado de Entregas para despacho e deslocamento, MeuMenu e Kardapi para demanda e ticket, e Delivery Center para tempos entre eventos históricos. Para **encomendas**, usar Melhor Envio e Loggi para composição, escala e calendário, com Correios e o estudo histórico da Loggi como validações de resultados. Para **condomínios**, modelar depósito, retirada e suporte como eventos distintos, com ZiBox e registros de portaria como referências específicas de cada operação. [Mercado de Entregas](https://mercadodeentregas.com.br/boletim/2026-11) · [MeuMenu](https://meumenuapp.com/dados-delivery-brasil/) · [Kardapi](https://kdpi.com.br/panorama/agosto-2026.json) · [Melhor Envio](https://melhorenvio.com.br/blog/wp-content/uploads/2026/04/ME-Envia-2026.pdf) · [ZiBox](https://zenodo.org/records/23239215)

## Ranking por utilidade

| Posição | Origem | Evidência utilizável | Limite principal |
|---|---|---|---|
| 1 | Mercado de Entregas | Série mensal, recortes SP/MG/RJ, percentis de frete e repasse, distância, etapas e falhas | Operações independentes da rede; iFood/99Food no canal de entrada identifica origem do pedido, sem inferir frota ou participação nacional |
| 2 | Delivery Center | Microdados de 378.843 entregas e 368.999 pedidos, prontos para recálculo local | Jan–abr/2021, caudas anômalas e reutilização dos arquivos sem autorização confirmada |
| 3 | MeuMenu e Kardapi | Pedidos reais de canal próprio, volume, perfil horário, ticket e frete | Concentração por estabelecimento; universos e vendas sem cancelamento variam |
| 4 | ZiBox e Minha Encomenda | CSVs oficiais, operações por hora e dia, retirada por limiar, falhas e suporte | Rede específica de armários. Retirada do morador ocorre depois da entrega |
| 5 | Loggi, Melhor Envio e Nuvemshop | Encomendas, frete e demanda de e-commerce com recortes regionais e sazonais | Pedidos pagos, envios postados e encomendas entregues são eventos distintos |
| 6 | Portal iFood, Cebrap, ANP e IBGE | Repasse por hora em entrega, preço municipal de combustível, oferta de trabalho | Bases com exposições diferentes. Custo por km depende do veículo e da jornada |
| 7 | Correios, Prosus e estudo Loggi | Checagem externa de volume, cumprimento de prazo postal e primeira tentativa | Agregados institucionais ou históricos, sem ligação entre os três universos |

O ranking prioriza proximidade com a simulação, recência, denominador e acesso verificável. Classes A e B descrevem a origem do dado. Cobre-se pesquisa amostral (C), indicadores institucionais (D), estudos (E), modelos (F) e sintéticos (G) na metodologia. Projeções comerciais e simulações da Q11 anterior ficaram fora da base observada. O material comunitário do last30days não forneceu indicadores quantitativos aptos para inclusão. O [registro bruto](raw.md) contém sua saída e os suplementos.

## Valores que já podem orientar a primeira calibração

| Variável | Valor e unidade | Exposição e uso |
|---|---|---|
| Frete de operação rápida | Novembro/2026: p25 R$ 7,79, p50 R$ 8,99, p75 R$ 11,97, p90 R$ 16,48 | Corridas concluídas com valor válido. Usar faixas condicionadas à distância quando disponíveis |
| Repasse bruto ao entregador | Novembro/2026: p25 R$ 6,55, p50 R$ 7,69, p75 R$ 9,83, p90 R$ 13,67 | Corridas concluídas com valor válido. Frete, repasse, receita e lucro exigem campos próprios |
| Oferta, aceite e coleta | 36,9% de ofertas recusadas. p50 até aceite 3,32 min. p50 aceite até coleta 7,37 min | Recusa por oferta e tempos por corridas válidas. Não multiplicar taxas entre denominadores |
| Distância e trânsito | p50 2,8 km. Coleta até entrega p50 11,31 min e p90 36 min | Operações independentes observadas em nov/2026. Usar também o recorte de capital/interior |
| Preparo histórico e ordem de eventos | Aceite do pedido até pronto p50 13,8 min, p90 28,35 min (337.887 pedidos). Pronto até coleta p50 1,67 min (315.762) | Delivery Center histórico. O segundo intervalo mede produto aguardando coleta. A espera do entregador requer registro de chegada |
| Demanda e ticket | MeuMenu: 54.030 pedidos confirmados, 63 estabelecimentos, p50 R$ 50, sexta a domingo 63,8%, 18h–21h 56,7%. Kardapi: 1.446 entregas em 3.231 pedidos, ticket delivery médio R$ 39,26 e taxa média R$ 1,87 | Perfis de negócio e coorte. A série horária Kardapi mistura canais. O ticket citado exclui taxa |
| Salário, repasse e custos | Cebrap: R$ 31,33/h brutos **em entrega**. Mercado de Entregas: p50 R$ 17,93/h na janela observada do entregador-dia elegível | Renda líquida exige custos, tempo disponível e km não pagos. ANP traz o custo local do litro de gasolina |
| Primeira tentativa | Cerca de 95% de sucesso em ~6 milhões de entregas Loggi, fev–abr/2021 | Referência histórica de encomendas, com microdados fechados. Ausência e problema de acesso continuam sem taxa contemporânea confirmada |
| Depósito, retirada e suporte | ZiBox: 189.291 depósitos em set/2026. Retirada até 1h, 4h, 24h e 48h: 21,9%, 49,9%, 87,0% e 96,6%. Suporte WhatsApp: 1.899 conversas, mediana de 9 mensagens, primeira resposta p50 37 s | Separar hora de chegada do pacote, tempo até retirada e tempo de resposta do suporte. A resolução do incidente é outra transição |

Fontes das linhas: [boletim de novembro](https://mercadodeentregas.com.br/boletim/2026-11) · [Delivery Center](https://www.kaggle.com/datasets/nosbielcs/brazilian-delivery-center) · [MeuMenu](https://meumenuapp.com/dados-delivery-brasil/) · [Kardapi](https://kdpi.com.br/panorama/agosto-2026) · [Cebrap/Amobitec](https://amobitec.org/renda-bruta-de-motoristas-e-entregadores-que-trabalham-com-apps-teve-crescimento-real-de-5-em-um-ano-revela-cebrap/) · [Estudo primeira tentativa](https://www.correlation-one.com/hubfs/Datafolios/Empowerment%202.0%20Capstone%20Project%20Datafolio/Team18_Datafolio.pdf) · [ZiBox operação](https://zibox.com.br/blog/melhor-armario-inteligente-condominio-dados-setembro-2026) · [ZiBox suporte](https://zibox.com.br/blog/como-funciona-suporte-zibox-dados-setembro-2026)

## Séries e uso estatístico

- **iFood e IBGE**. O Portal iFood publicou 26,44 km/h em São Paulo, 27,12 km/h em Belo Horizonte e 29,63 km/h no Rio de Janeiro para entregadores em rota em 2025. O ganho médio Nuvem foi R$ 30,07/h no primeiro trimestre de 2026. O SIDRA retornou 2022, 2024 e 2025 de renda e horas habituais dos usuários de app de entrega no trabalho principal. A tabela inclui outras ocupações e publica coeficientes de variação amostral. [Portal iFood](https://institucional.ifood.com.br/portal-de-dados-ifood/) · [Release iFood](https://institucional.ifood.com.br/releases/ifood-lanca-portal-de-dados-que-compartilha-informacoes-ineditas-sobre-entregadores/) · [SIDRA 10257](https://apisidra.ibge.gov.br/values/t/10257/n1/all/v/all/p/all) · [SIDRA 10258](https://apisidra.ibge.gov.br/values/t/10258/n1/all/v/all/p/all)
- **Portaria humana e atendimento comercial**. A Minha Encomenda relata p50 de aproximadamente 6,5 h entre recebimento na portaria e retirada pelo morador em 90 dias até nov/2026. OlaClick publica médias de 170 s e 8 s para resposta comercial de WhatsApp nas configurações que compara. Esses pontos se aplicam aos respectivos fluxos. [Minha Encomenda](https://minhaencomenda.app/#resultados) · [OlaClick](https://olaclick.com/estudio-restaurantes-delivery-no-brasil/)
- **Renda líquida em cenários**. Para 40 h semanais, quatro semanas por mês e 20% de ociosidade, o exercício do Cebrap reporta R$ 20/h líquidos. Esse valor depende dos custos e da jornada assumidos pelos autores. As cifras do exercício entram em estimated_value. [Cebrap/Amobitec](https://institucional.ifood.com.br/wp-content/uploads/2025/06/Lancamento_CEBRAP_AMOBITEC_25-06-2025.pdf#page=20)

- **Entrega rápida**. O índice nacional reflete os meses de dez/2025 a nov/2026. SP, MG e RJ aparecem onde o portal publicou recortes. Use datas, unidade e recorte exatos para comparar edições. O catálogo preserva a precisão distinta do índice e do boletim.
- **Encomendas e comércio**. Radar D2C mensal de fev a nov/2026. Melhor Envio 2026 usa dados de 2025 e os pontos rotulados do gráfico permanecem esparsos. MCom publica a série de encomenda não urgente em até nove dias úteis. Os recortes de 2025 e 2026 são os meses explicitamente exibidos nos PDFs consultados.
- **Portaria e contexto municipal**. Compare volumetria ZiBox na mesma coorte. Na ANP, extraí gasolina comum por posto-data em São Paulo, Campinas, Belo Horizonte, Uberlândia, Rio de Janeiro e Niterói. Os agregados de novembro têm média, mediana, desvio amostral, mínimo, máximo e N. As semanas nas bordas representam apenas as coletas presentes no CSV de novembro.
- **Dependências**. Prefira contagens por faixa e percentis condicionados fornecidos pela própria fonte. Quantis publicados viram metas empíricas. Uma média isolada não determina forma de distribuição. Dependências conjuntas entre clima, turno, modal, distância, loja e incidente continuam sem identificação. Mantenha histogramas separados por coorte e preserve a massa fora dos limiares da CDF.
- **Validação cruzada**. Calibre distância e preço do delivery rápido no Mercado de Entregas. Compare com Delivery Center na faixa geográfica e no modal disponíveis, preservando a diferença de período. Valide demanda de refeições por janela no MeuMenu e no Kardapi e valide capacidade dos armários com as contagens por hora e o giro. Compare ticket somente quando composição, canal e definição equivalerem.
- **Volumes divergentes**. O relatório Prosus HY2027 informa 92 milhões de pedidos da vertical food delivery em set/2026. O FY2025 publica mais de 120 milhões de pedidos totais em mar/2025. A base guarda os dois como métricas de escopos distintos.
- **Mercado de entregadores**. Separar pagamento por hora efetivamente em entrega, janela entre primeira e última conclusão, hora logada, hora agendada em bloco e renda habitual declarada. Calcular lucro líquido por jornada com custos deduzidos explicitamente. Tarifa mínima iFood, anúncios da 99Food e piso por bloco Amazon Flex são regras específicas de suas coortes.

[Índice mensal](https://mercadodeentregas.com.br/indice-de-precos) · [Radar D2C](https://www.nuvemshop.com.br/radar-ecommerce-d2c/) · [ANP](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis) · [Prosus](https://www.prosus.com/investors/financial-information/results)

## Como usar os arquivos

- [sources.csv](sources.csv) consolida uma entrada por origem ou programa de medição, incluindo acesso, cobertura e limitações. As publicações irmãs ficam rastreáveis em evidence_url.
- [indicators.csv](indicators.csv) contém uma linha por observação, estatística ou regra. O separador é vírgula, o decimal é ponto e o arquivo usa UTF-8 com BOM. Em linhas calculadas, sample_n registra o N disponível. Em números imprecisos, statistic preserva a forma publicada, inclusive aproximação e limites.
- [time-series.csv](time-series.csv) e [distributions.csv](distributions.csv) são recortes que mantêm o mesmo indicator_id. Podem compartilhar linhas com a tabela principal. As distribuições registram categorias, quantis ou CDF, conforme publicado.
- [datasets.csv](datasets.csv) identifica formato, nível de agregação, esquema e confirmação de acesso. [simulation-parameters.csv](simulation-parameters.csv) vincula as observações aproveitáveis a um uso e às limitações. As estimativas que exigiriam hipótese ficam em branco.
- [queries.md](queries.md) registra as famílias de consulta e [gaps.md](gaps.md) indica quais problemas podem ser testados sinteticamente e quais exigem medição real.

O resultado sustenta parâmetros marginais e checks de volume, custo e prazo. A mensuração de espera na portaria, conversas de entrega e causas de falha exige instrumentar eventos por tentativa com parceiros.


