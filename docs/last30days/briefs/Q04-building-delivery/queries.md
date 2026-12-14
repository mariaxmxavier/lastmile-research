# Consultas · Q04

Brasil, incidentes de 14/12/2025 a 13/12/2026 inclusive. Documentos operacionais sem data explícita indicam o estado da página na consulta. Infraestrutura e métodos sem corte retroativo. Cruzamento com Q01 para diferenças de praça e expansão, Q02 para dataset operacional e problemas, e 03-tempos-de-espera para eventos e definição de espera. Fontes repetidas dos briefs contam uma vez.

## last30days local

Raiz do repositório e SKILL_DIR absoluto para .agents/skills/last30days. Python 3.14.3 validado. LAST30DAYS_CONFIG_DIR apontou para .config/last30days absoluto, com .env existente. LAST30DAYS_NATIVE_SEARCH=1. --diagnose --include-research-backend selecionou local, sem X autenticado, yt-dlp ou ScrapeCreators. --resolve-save-dir foi usado com o destino temporário isolado last30days-q04-building. Termos de pesquisa em pt-BR.

```text
last30days.py 'entrega em condomínio e portaria no Brasil' --days 365 --as-of 2026-12-13
--emit=compact --plan - --search reddit --subreddits brasil,riodejaneiro,Aracaju
--dedicated-subreddits ifood,mercadolivre --save-dir=<resolvido> --save-suffix=q04
```

Plano por stdin com intent factual, strict_recent, cluster story, fonte Reddit. Consultas propostas, em ordem: “entregador condomínio portaria apartamento entrega Brasil” (1,0), “ifood portaria condomínio entregador descer apartamento” (0,9), “mercado livre shopee amazon portaria entregador encomenda condomínio” (0,9), “entregador condomínio acesso interfone elevador portaria” (0,8). O motor executou as duas primeiras, conforme o log. Subreddits resolvidos a partir dos resultados WebSearch, sem equivalentes validados das oito marcas. A investigação por plataforma foi feita no WebSearch. Cache de acompanhamento 0070ab6e0da245d5aaf7fd00ce48e9b6.

## Principais buscas WebSearch executadas

| Escopo | Termos principais, compostos em lotes |
|---|---|
| iFood | entregador portaria condomínio apartamento 2026 15 minutos Grana Certa Brasil; primeiro ponto de contato portaria cliente iFood esperar 10 minutos; portão errado entrada social serviço portaria; r/ifood, Aracaju, Campinas e Rio |
| 99Food | condomínio subir portaria reclamação 2026 Fortaleza São Paulo; Fortaleza entregador acesso portaria 400 metros; cancelamento portaria 99Food |
| Keeta | entregador portaria endereço errado condomínio apartamento Reclame Aqui 2026; cadastro central ajuda endereço GPS chegada condomínio |
| Rappi | entregador portaria condomínio não subir Reclame Aqui 2026; consulta da resposta oficial e data no caso do Rio |
| Uber Envios | entrega portaria condomínio recebedor código ajuda Brasil; destinatário 8 minutos; Uber Flash 2026 portaria e recusa |
| Mercado Livre | entregador portaria condomínio destinatário ausente; shipments substatus receiver_absent bad_address delivery_attempts Envios Flex; Reddit palavra-chave e condomínio não localizado |
| Amazon Flex | Brasil entrega portaria tentativa destinatário ausente; site Flex código OTP condomínio; relatos de varejo como indício indireto |
| Shopee | SPX condomínio tentativa endereço comprovante; portaria eletrônica e remota; entrega de itens grandes |
| Regras locais | portaria entregador condomínio 2026 Rio e Recife; Lei 9226, vigência e suspensão |
| Endereços e acessos | CNEFE IBGE 2022, CSV, Fortaleza, São Paulo, CEP, complemento, contagem e geobr; GeoSampa WFS edificacao; OSM entrance/service/main e Geofabrik; Overture e Google Open Buildings |
| GPS e indoor | LaDe Cainiao trajectory, UJIIndoorLoc UCI, IPIN, SUMO Persons, modelagem de elevador e tempos verticais |
| Tentativas e rota | iFood Logistics, Envios Flex, Amazon Routing Challenge, last mile failed delivery, DIMACS Loggi CVRPLIB e simulação em edifícios |

Prioridade a fontes de primeira mão quando a alegação é uma regra ou campo. Para incidentes, data e praça foram lidas no corpo da página quando acessível. Em caso de discrepância, o CSV informa qual dado veio da publicação, do relato, de 03-tempos-de-espera ou do índice. Portaria de armazém Shopee e coleta em shopping foram excluídas da etapa de entrega. Reddit sem autoria profissional verificável recebeu marca de autodeclaração. 

