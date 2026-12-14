# Registro bruto · Q04

🌐 last30days · entrega em condomínio e portaria no Brasil · Dec 14, 2025 to Dec 13, 2026 · v4.10.0

O cabeçalho interno do arquivo bruto apresenta 2025-12-14 a 2026-12-14, enquanto o badge fecha em 2026-12-13. A curadoria usou o limite inclusivo de 13/12, horário do Brasil. Execução local completou em 94,4 s. Reddit foi a única fonte buscada pelo motor nesta execução. Houve throttling Brave/DDG/Startpage na rota de busca do Reddit e HTTP 422 em algumas buscas Arctic Shift de r/mercadolivre e r/riodejaneiro. O suplemento e as listagens ainda renderam resultados. O motor não buscou X, YouTube, TikTok ou Instagram. WebSearch complementou as fontes e marcas.

Entre os itens do motor, a discussão no Mercado Livre sobre palavra-chave confirma que há controvérsia de procedimento e sinais de cliente ausente, mas o post não detalha travessia de portaria. Os destaques gerais sobre cupons, ganhos, velocidade ou transporte de pizza ficaram fora da síntese de edifícios. A evidência de fila de serviço, cadastro e pino do relatório vem de buscas web dirigidas e 03-tempos-de-espera. [Item do motor sobre palavra-chave](https://www.reddit.com/r/mercadolivre/comments/1wdww33/)

```text
---
✅ All agents reported back!
├─ 🟠 Reddit: 15 threads │ 563 upvotes │ 223 comments
├─ 🗣️ Top voices: r/ifood, r/mercadolivre
├─ 🕒 Limited recent data: only 1 of 15 dated items are from the last 7 days.
└─ 📎 Raw results saved to ~/AppData/Local/Temp/last30days-q04-building/entrega-em-condom-nio-e-portaria-no-brasil-raw-q04.md
---
```

## Verificação de fontes de dados

- GeoSampa, WFS 2.0.0. GetCapabilities HTTP 200 lista geoportal:edificacao. GetFeature com count=3 e outputFormat=application/json devolveu 3 polígonos; resultType=hits devolveu 2.817.745 feições. Campos de identificador de lote, área, altura, escala, fonte e datas observados. Fonte e horário do servidor podem estar em UTC.
- OSM API 0.6. Bbox -46.657,-23.558,-46.655,-23.556 HTTP 200. XML com 1.434 nós, uma tag entrance e 97 tags building. Repetição recebeu HTTP 429. Não extrapolar contagens. Kumi não devolveu JSON parseável.
- CNEFE. Índice e documentação oficiais conferidos no WebSearch. Listagens FTP CSV expiraram em tentativas de leitura direta; código geobr e manual cnefetools responderam HTTP 200. 106.814.877 endereços informados pelo IBGE via Agência Gov; aproximadamente 111 milhões de espécies segundo IBGE. Nenhum download integral alegado.
- Google Open Buildings. CSV de limiares por célula S2 HTTP 200, 312 registros e 10 colunas. Teste confirma artefato auxiliar, sem contagem ou arquivo de footprints brasileiro validado.
- Cainiao LaDe. API Hugging Face HTTP 200 com delivery, pickup, road-network e data_with_trajectory_20s. Arquivo delivery_five_cities.csv HTTP 200 com cabeçalho de 15 campos e primeira linha lida; o visualizador integral acusou cast error. 
- UJIIndoorLoc. ZIP HTTP 200. Ambos CSVs lidos até o fim, 19.937 e 1.111 linhas e 529 colunas cada. Sem saída de amostras individuais.
- Loggi/CVRPLIB. Catálogo HTTP 200 lista seis instâncias. Download id 268 HTTP 200 confirma Loggi-n401-k23, Belém, DIMENSION 401, CVRP, matriz explícita lower-row e capacidade 100.
- Mercado Livre Envios Flex. Documentação encontrada no índice com subestados receiver_absent e bad_address. Acesso direto pelo leitor WebSearch falhou; página do manual PDF e procedimento de ausência constam no índice. Sem chamadas de produção.
- Delivery Center e Amazon Routing Challenge reutilizam verificações de Q02. iFood Logistics reutiliza evidência documental de 03-tempos-de-espera. Nenhum destes verificou os cinco relógios do destino.

## Limites de reaproveitamento

O link 99Food do relato do entregador passou a mostrar reclamação desativada. Para rastreabilidade, E03 conserva a localização/data registrada em 03-tempos-de-espera e o mecanismo ainda indexado no buscador. Os relatos de Shopee e Amazon de varejo preservam a atribuição à marca de compra e deixam a prestadora logística em aberto. Recife foi localizado como projeto publicado; a lei do Rio foi verificada no Diário e no índice de vigência. O corpus curado está em [evidence.csv](evidence.csv).

