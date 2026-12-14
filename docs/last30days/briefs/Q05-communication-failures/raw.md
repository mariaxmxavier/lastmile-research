🌐 last30days · Falhas de comunicação nas entregas de refeições e encomen... · Dec 14, 2025 to Dec 13, 2026 · v4.10.0

# Registro de fontes e execução Q05

Execução local do motor instalado em `.agents/skills/last30days`, Python 3.14 validado com `-I`, diretório de trabalho na raiz, `LAST30DAYS_CONFIG_DIR=F:\repos\ifood\lastmile-research\.config\last30days`. O arquivo `.env` já existia. A opção de diretório único foi passada ao resolver normal e o valor retornado foi usado na execução. Sem uso de cookies do navegador. A busca web nativa foi habilitada para pesquisa complementar. O diagnóstico selecionou backend local e apresentou Reddit, Hacker News, Polymarket, GitHub, DripStack, dev.to, V2EX e Juejin como disponíveis. A execução efetivamente pesquisou Reddit e GitHub. X não estava autenticado e yt-dlp não estava disponível.

```text
last30days.py --resolve-save-dir --save-dir=C:\Users\dudax\AppData\Local\Temp\lastmile-q05-20261213
last30days.py --diagnose --include-research-backend
last30days.py doctor --cached --json
last30days.py "Falhas de comunicação nas entregas de refeições e encomendas no Brasil" --days=365 --as-of=2026-12-13 --emit=compact --plan - --subreddits=ifood --no-browser-cookies --save-dir=C:\Users\dudax\AppData\Local\Temp\lastmile-q05-20261213 --save-suffix=q05
```

Saída 0, coleta reportada de 36,5 segundos. ID de cache `6f6b601890074189ad7a14c0b6427b8b`. O badge mostra 13/12/2026 e o cabeçalho técnico do bruto termina em 14/12/2026. A análise aceita até 13/12/2026 inclusive. Saíram duas subconsultas `primary` e `preparo` do plano externo de quatro. Houve pesquisa GitHub de resgate fora do escopo, em torno de “falhas de comunicação”. Os doze itens foram rejeitados na triagem pela relação insuficiente com entregas. A busca de site do Reddit apareceu como `skipped-cached`, a cascata web retornou zero com Brave, DDG e Startpage limitados, e o suplemento Arctic Shift recuperou candidatos. Os dois resultados Reddit retidos pelo motor discutem score/alocação e entrada no trabalho de bicicleta, sem episódio relevante para Q05. Nenhuma dessas fontes foi usada como constatação material. X, YouTube, TikTok e Instagram não tiveram coleta no motor. O suplemento web indexado recuperou fontes atribuíveis em r/ifood, r/antitrampo, Google Play, Reclame Aqui e o vídeo listado abaixo, sem recuperar áudios ou transcrições de conversas de entrega.

```text
---
✅ All agents reported back!
├─ 🟠 Reddit: 2 threads │ 32 upvotes │ 12 comments
├─ 🐙 GitHub: 12 items │ 2 comments
├─ 🗣️ Top voices: r/ifood
├─ 🕒 Limited recent data: only 2 of 14 dated items are from the last 7 days.
└─ 📎 Raw results saved to ~/AppData/Local/Temp/lastmile-q05-20261213/falhas-de-comunica-o-nas-entregas-de-refei-es-e-encomendas-no-brasil-raw-q05.md
---
```

## WebSearch Supplemental Results

As URLs das fontes retidas, com data, papel, observação e limitação, estão em [evidence.csv](evidence.csv). Abaixo estão os cruzamentos mais relevantes e os descartes ou qualificações que afetam a interpretação.

| Fonte | Observação bruta para triagem |
|---|---|
| [iFood guia](https://entregador.ifood.com.br/wp-content/uploads/2019/04/Delivery_de_Dicas.pdf#page=6) + [ocorrência relatada](https://www.reddit.com/r/antitrampo/comments/1pyv9qv/um_dia_de_cão_como_entregador_de_ifood_pensando/) | Guia lista chat e ligação. Autor descreve código inserido após entrega física e bloqueio de conclusão por localização. |
| [99Food guia da loja](https://99app.com/99food/restaurantes/guias/link-de-whatsapp-rastreavel-guia-do-estabelecimento/) + [lojista](https://www.reclameaqui.com.br/99food/entregadores-chegando-antes-do-tempo-de-preparo-impacto-no-servico-e-avaliacoes-negativas_A5yzig-lxo3o-uKL/) | Onboarding e mitigação variam com a logística da loja. Reclamação descreve motoboy enviado cedo. Reabertura da página do relato falhou em uma consulta; trecho indexado e referência do brief 03 sustentam a pista. |
| [Keeta termos](https://www.mykeeta.com/contents/user.html?locale=pt-BR&region=BR) + [app](https://play.google.com/store/apps/details/KeeTa_Rider?hl=pt_BR&id=com.sankuai.sailor.courier) | Termos definem verificação no encontro. Avaliação descreve que voltar a telas desmarca chegada e que foto faz desaparecer o código digitado. |
| [Rappi termos](https://legal.rappi.com/brazil/termos-e-condicoes-de-uso-de-plataforma-virtual-entregador-rappi/) + [app](https://play.google.com/store/apps/details?hl=pt&id=com.rappi.storekeeper) | Canal oficial de reclamação no aplicativo. Avaliação descreve distância entre recepção do condomínio e local aceito pelo app. |
| [Uber Envios em 11/12](https://www.uber.com/br/pt-br/blog/uber-envios-receba-solicitacoes-de-envio-de-artigos-pessoais-por-meio-do-app-da-uber/?uclick_id=5b5090a9-7197-4380-8b25-9523edac23c6) | Nome e telefone e orientação de espera e retorno, com camadas de solicitante e destinatário. |
| [Mercado Livre Flex API](https://developers.mercadolivre.com.br/pt_br/tendencias/envios-flex) + [autora Extra](https://www.reclameaqui.com.br/mercado-livre/entregadora-do-envios-extra-nao-recebe-pagamento-e-tem-gastos-extras-por-falha-no-sistema_pdXb-Q-Dnpa0yEV4/) | O evento Flex documentado é de próxima parada. O retorno contestado veio de trabalhadora Extra em Sumaré. |
| [Amazon Flex FAQ](https://flex.amazon.com.br/faq) + [app](https://play.google.com/store/apps/details?hl=pt_BR&id=com.amazon.flex.rabbit) | Máscara protege o telefone do trabalhador. Uma avaliação brasileira descreve resistência a atender, áudio inadequado e atraso percebido. |
| [SPX site](https://spx.com.br/br/) + [Jundiaí](https://www.reclameaqui.com.br/shopee-express/sou-entregador-e-meus-pacotes-de-devolucao-estao-retidos-no-hub-de-jundiai_FN0zuZrhiXZSkH3f/) | Logística de encomenda em rede. Trabalhador relata problema de endereço e escalonamento após retorno. |
| [Curitiba](https://periodicos.unb.br/index.php/tg/article/download/60552/45331#page=8) + [UOL](https://www.uol.com.br/carros/colunas/paula-gama/2026/12/11/velocidade-abaixo-do-esperado-como-apps-cobram-pressa-de-entregadores.htm) + [YouTube](https://www.youtube.com/watch?v=vL5mcZkX9mk) | Cruzamento de pesquisa localizada, depoimento jornalístico com posições de empresas e vídeo para contracaso de pedido pronto sem coleta. |

**Descartes de atribuição.** Um relato com título iFood em página identificada como 99Food não foi usado para atribuir o caso a nenhuma das marcas. A página oficial de destinatário não localizado da 99 refere-se ao 99Entrega. O guia 99Food de verificação para retirada presencial do cliente descreve outro fluxo. O Reclame Aqui possui empresa homônima Amazonflex de embalagens. Usou-se o relato indexado sob Amazon e com referência ao produto Flex no texto, sem validar os fatos da contestação. Uma postagem sobre múltiplas encomendas do Mercado Livre apareceu em duas comunidades e não foi usada como corroboração.

**Testes de dados.** API Hub `/api/datasets/<id>`, Datasets Server `/size` e `/first-rows`, download direto `/resolve/main/<arquivo>` e leitura seletiva por formatos. JSONL contado por linha desserializada, CSV contado com parser, e amostras binárias verificadas pelo identificador do formato (PAR1, RIFF, OggS). No UserSim, foram contados apenas rótulos de idioma e nomes de campos, sem reproduzir o material de atendimento. No Sakaguchi, o arquivo agregado tinha 949 linhas, enquanto o índice de splits totalizava 944. O download do CSV federal falhou por DNS e a referência foi mantida como candidata. [Resultados por base](datasets.csv)
