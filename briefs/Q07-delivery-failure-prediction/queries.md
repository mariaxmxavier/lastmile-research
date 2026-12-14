# Consultas e critérios do Q07

A janela manual foi 14/12/2025 a 13/12/2026 pela data de ocorrência ou, na falta desta, pela postagem identificada. Dados e papers foram elegíveis sem corte. Para busca recente, papel do declarante, produto, etapa e praça foram verificados quando disponíveis. Reportagem, relato, política, schema e telemetria têm escopos distintos. Casos idênticos do checkpoint são referências cruzadas sem recontagem. Os relatórios 01, 02, 03 e Q03–Q06 deram contexto e limites.

## Pesquisa local

Skill local v4.10.0 executada a partir da raiz com Python 3.14, configuração absoluta no repo, fonte local, pesquisa web nativa sinalizada e sem cookies. O diagnóstico acusou GitHub, Reddit público e outras fontes gratuitas. O resolvedor retornou pasta temporária exclusiva, mantida na execução.

~~~text
last30days.py "Previsão de atrasos cancelamentos e tentativas malsucedidas para entregadores de refeições e encomendas no Brasil"
  --days 365 --as-of 2026-12-13 --emit=compact --plan -
  --save-dir=<retorno do resolvedor>
  --subreddits=ifood,deliverybrasil,antitrampo,saopaulo,brasil --no-browser-cookies
~~~

Plano factual em JSON pelo stdin, com recência balanceada e quatro consultas propostas. O motor executou as duas primeiras.

| Rota | Termos |
|---|---|
| primary | entregador iFood 99Food Keeta Rappi atraso restaurante pedido cliente ausente |
| parcel | entregador Uber Envios Mercado Livre Amazon Flex Shopee SPX tentativa insucesso |
| preparo | iFood 99Food Keeta Rappi fila restaurante motoboy espera |
| handoff | entregador cliente ausente portaria endereço entrega Brasil |

## WebSearch complementar e acesso direto

| Recorte | Termos representativos |
|---|---|
| iFood | “logistics order events preparation time ARRIVED_AT_ORIGIN expectedPreparationEndTimestamp site:developer.ifood.com.br”, “iFood Analytics timeAtOrigin” |
| 99Food | “99Food entregador tempo preparo atraso restaurante pedido loja Fortaleza”, “site:99app.com política cancelamento atraso ausência cliente”, “despacho antes de dar pronto 99Food Reclame Aqui” |
| Keeta | “Keeta Brasil OpenDelivery API order preparation Santos Guarulhos entregador”, “site:api-docs.mykeeta.com cancellation reason codes” |
| Rappi | “Rappi developer integration cookingTime preparation time Brasil entregador atraso” |
| Uber Envios | “Uber Envios Brasil destinatário ausente PIN Uber Direct delivery quote webhooks” |
| Mercado Livre | “Mercado Livre Envios Extra percurso pacote não entregue”, “Envios Flex receiver_absent buyer_rescheduled” |
| Amazon Flex | “Amazon Flex Brasil FAQ pacote não entregue devolver estação site:flex.amazon.com.br” |
| Shopee | “Shopee SPX motorista prazo tentativa devolução site:spx.com.br” |
| Pesquisa | DOI 10.1111/poms.13926 e 10.1287/trsc.2022.1173, TCC UFC de Lima, Revista Ubiquidade 1673, arXiv 2306.10675. O PDF da Ubiquidade e o PDF UFC foram extraídos localmente. |
| Bases | “Delivery Center nosbielcs”, “Dataset Search last mile delivery Brazil Olist”, “Hugging Face LaDe”, “Loggi BUD”, “Zenodo Food Delivery Dataset from India”, “Kaggle ETA weather traffic food delivery”. API Kaggle e Hugging Face testadas diretamente. O buscador geral de datasets não revelou uma base nacional atual validada com tentativas e features prévias. |
| Contexto | “INMET dados históricos CSV Open-Meteo historical forecast previous runs”, “São Paulo CET lentidão histórico API Waze”, “TomTom Traffic Stats route analysis historical”, GeoSampa/CNEFE/OSM do Q04. |

Foram abertos endpoints públicos, documentos e amostras de download. APIs privadas e acesso a credenciais de produção ficaram fora do levantamento. Datas de cobertura dos datasets não equivalem a datas de cada evento. Status de acesso é ponto no tempo.
