# Consultas e critérios de Q05

**Execução** em 13/12/2026. Problemas no Brasil entre 14/12/2025 e 13/12/2026, inclusive. A pesquisa de documentação, artigos e bases de dados aceitou publicações históricas quando úteis. Foram consultados os briefs 01, 02 e 03 e seus catálogos de mercado, perdas e tempos de espera.

## last30days

Tópico em português sobre falhas de comunicação nas entregas de refeições e encomendas no Brasil. A consulta principal investigou contato com cliente e portaria. Antes da consulta anual, a pesquisa web resolveu o subreddit r/ifood e distinguiu as modalidades das marcas para os recortes dedicados de WebSearch. Sem alvo ativo de X ou YouTube no motor, e sem hipótese que exigisse previsão de mercado. O foco do motor foi o domínio da falha. A comparação por marca foi feita via pesquisa web direta, sem atribuir ao motor uma execução de oito marcas.

Plano enviado em JSON por stdin (`factual`, `balanced_recent`, `none`). Consultas planejadas:

1. `entregador iFood cliente portaria` · Reddit e GitHub · peso 1,0.
2. `entregador iFood restaurante pedido pronto` · Reddit · peso 0,8.
3. `entregador encomenda portaria cliente Shopee` · Reddit · peso 0,7.
4. `entregador suporte Keeta iFood 99Food` · Reddit · peso 0,6.

O motor registrou execução das duas primeiras e buscas de resgate a partir dos termos do tópico. O registro da execução detalha cobertura e resultado. [Registro](raw.md)

## WebSearch em PT-BR

Foram usados grupos de termos curtos por marca para evitar que nomes mais indexados dominassem a consulta. Exemplos das consultas efetivamente usadas:

| Eixo | Consultas |
|---|---|
| iFood | `iFood entregador cliente não localizado chat telefone código portaria site:entregador.ifood.com.br`; `iFood tempo de preparo pedido pronto notificar entregador site:blog-parceiros.ifood.com.br OR site:developer.ifood.com.br`; `2026 site:reddit.com/r/ifood entregador portaria não responde cliente chat atraso restaurante motoboy` |
| 99Food | `99Food entregador chat cliente endereço restaurante pedido pronto site:99app.com`; `99Food cliente não localizado código entrega entregador site:99app.com`; `site:reclameaqui.com.br "99Food" "entregadores chegando antes" tempo preparo` |
| Keeta | `Keeta entregador contato cliente PIN chat endereço Brasil entrega Keeta suporte`; `Keeta entregador Brasil suporte Central do Entregador pedido pronto código site:keeta-global.com OR site:mykeeta.com OR site:keeta.com.br` |
| Rappi | `Rappi Entregador Brasil "suporte" "chat" Soy Rappi Google Play Entregador`; `Rappi entregador cancelamento multiplas coletas site:reclameaqui.com.br 2026` |
| Uber Envios | `Uber Envios destinatário PIN telefone Brasil motorista entrega site:uber.com`; `2026 Uber Envios motorista código telefone destinatário devolução reclamação site:reclameaqui.com.br` |
| Mercado Livre | `Mercado Livre Envios Extra entrega contato comprador não está casa motorista aplicativo site:mercadolivre.com.br OR site:mercadopago.com.br`; `Mercado Envios Extra termos e condições "9.7" endereço` |
| Amazon Flex | `Amazon Flex Brasil aplicativo contato cliente código entrega portaria site:flex.amazon.com.br`; `2026 Amazon Flex Brasil entregador app suporte endereço entrega conta desativada Rio Amazon Flex` |
| Shopee | `site:spx.com.br motorista parceiro entrega Shopee destinatário tentativa comprovante`; `Brazil 2026 Shopee entregador devolução não conclui endereço geolocalização site:reclameaqui.com.br SPX motorista parceiro` |
| Região, imprensa e academia | `2026 Keeta 99Food iFood Rappi entregador atraso restaurante comunicação entregador pesquisa imprensa motoboy`; `site:envios.amazon.com.br OR site:flex.amazon.com.br cidade Amazon Flex Brasil Manaus Recife Rio São Paulo 2026`; busca no PDF Fairwork/Redlatt por metodologia e amostra |
| Texto e diálogo | `dataset português brasileiro diálogos atendimento consumidor suporte intenções áudio fala espontânea CETUC CORAA MultiWOZ português MASSIVE bitext delivery huggingface`; `dataset entregas suporte diálogo logística chat delivery customer support dataset food delivery dialogue tracking csv Brazil Portuguese Kaggle Hugging Face`; `MultiWOZ-PT Github dados licença version portuges` |
| Voz e dados públicos | `CORAA ASR v1 huggingface dataset num samples nicolau pt-br license`; `site:gov.br Consumidor.gov.br dados abertos relato descrição base completa 2026 campos`; consultas à API do Hugging Face Hub e Datasets Server, download de arquivos candidatos e consulta à API de conteúdo do GitHub |

**Triagem.** A = documento de primeira parte (confirma procedimento, campo ou declaração, conforme a fonte). B = estudo ou reportagem (identificar a amostra ou quem depôs). C = trabalhador que se identifica em relato público (demonstra mecanismo alegado). D = outra perspectiva, testemunho indireto ou vídeo opinativo. Manter casos sem cidade como geografia indeterminada. Fonte de procedimento sem data aparece como regra observada na consulta, sem atribuição de vigência histórica contínua. Termos e snippets indexados que misturam marcas ou modalidades foram excluídos para a atribuição direta. Duplicatas entre canais públicos não contam como corroboração.
