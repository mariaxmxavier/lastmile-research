# Consultas e rastreabilidade da Q11.2

Janela: 14/12/2025 a 14/12/2026, com prioridade para 2026 e depois 2025. Literatura e datasets históricos entram sem filtro de recência, com o período original registrado. Brief base: [Q11](../Q11-real-world-delivery-data/report.md) e [Q11.1](../Q11.1-data-gaps/report.md). Saída integral do motor: [raw.md](raw.md) e [raw-courier-dialogue.md](raw-courier-dialogue.md).

## Leitura obrigatória (Passo 0)

- Lidos integralmente: Q11 report.md, gaps.md, queries.md, datasets.csv e sources.csv; Q11.1 report.md, gaps.md, queries.md, datasets.csv, sources.csv, gap-resolution.csv, simulation-parameters.csv (primeiras linhas e colunas) e raw.md (trechos de acesso).
- Não reabertos integralmente: Q11 indicators.csv (674 KB), distributions.csv, time-series.csv, simulation-parameters.csv com 1.674 linhas e raw-courier-handoff.md. Consultados por busca de texto para IDs, nomes e variáveis.
- Lidos por busca de texto (grep): Q03-platform-selection, Q04-building-delivery, Q05-communication-failures, Q06-incident-resolution, Q07-delivery-failure-prediction, Q08-existing-solutions e sintese-Q03-Q07.md. Foram usados para os conflitos de licença (LaDe, Delivery Center, Olist) e para a lista de datasets de Q04 e Q06.
- Convenções copiadas de Q11.1: cabeçalhos de datasets.csv, indicators.csv, simulation-parameters.csv, sources.csv e gap-resolution.csv. As colunas de Q11.2 seguem os mesmos nomes, com acréscimos em gap-resolution.csv (`status_change_vs_Q11.1`) e parameter-mapping.csv.

## Motor last30days (Passo 1)

| Passo | Consulta ou ação | Resultado |
|---|---|---|
| Skill | Invocação de `last30days` com os dois tópicos, `--days 365`, `--as-of 2026-12-14` | Carregado. Raiz de SKILL.md em `.claude/skills/last30days` (checkout do repositório, não marketplace) |
| Pré-voo | Python 3.14.3 em `C:/Users/dudax/.local/bin/python3.14.exe`, validado com `-I` (versão 3.12+) | OK |
| Config | `LAST30DAYS_CONFIG_DIR=F:/repos/ifood/lastmile-research/.config/last30days` | Definido antes de cada chamada ao motor |
| Diagnóstico | `--diagnose --include-research-backend` | Fontes ativas: reddit, hackernews, polymarket, github, dripstack, devto, v2ex, juejin, grounding. Sem X, YouTube, TikTok, Instagram (sem chaves ou ferramentas). Sem yt-dlp |
| Diretório de salvamento | `--resolve-save-dir` | Retornou `F:\repos\ifood\lastmile-research\docs\last30days\briefs`. Os arquivos brutos foram movidos para Q11.2 |
| Pesquisa host (Passo 0.55) | WebSearch com `food delivery courier AI agent benchmark dataset simulator subreddit reddit community` e `delivery de refeições entregador dataset simulador benchmark agente de IA 2026` | Subreddits não encontrados. Acadêmicos: DeliveryBench, LLM-DR, Argo-Bench, CAMO, FDE-Gym, 2608.10897 |
| Plano (Passo 0.75) | Plano em JSON via `--plan -` com `LAST30DAYS_NATIVE_SEARCH=1` | Enviado por arquivo de entrada (`plan1.json`, `plan2.json`) no diretório de scratch |
| Execução 1 | Tópico "datasets e simuladores de entrega de refeições para avaliar agentes de IA" | Saída salva em [raw.md](raw.md). Reddit inacessível (search skipped-cached; brave, ddg e startpage com limite). Hacker News e Dripstack retornaram 23 itens genéricos (podcasts e newsletters). Sem evidência relevante |
| Execução 2 | Tópico "courier customer dialogue dataset food delivery benchmark" | Saída salva em [raw-courier-dialogue.md](raw-courier-dialogue.md). Mesmo padrão: 26 itens, sem evidência relevante |
| Nota | A primeira tentativa de execução 1 foi interrompida pelo pipe para `head` e não gravou saída. Repetida com redirecionamento para arquivo | Sem efeito sobre o resultado |

Conclusão sobre o motor: as duas execuções foram feitas, como exige o protocolo, mas não produziram evidência utilizável para o tema. A parte de evidência foi suprida por pesquisa direta (Passo 2) e verificação em fontes primárias.

"$superpowers" foi citado no pedido, mas não existe como skill disponível neste ambiente; não foi invocado.

## Pesquisa host (Passo 2), WebSearch

| Consulta | Achado usado |
|---|---|
| food delivery courier AI agent benchmark dataset simulator subreddit reddit community | DeliveryBench (arXiv 2512.19234); LLM-DR (arXiv 2603.12559); Argo-Bench (arXiv 2610.02122); CAMO (arXiv 2604.14691) |
| delivery de refeições entregador dataset simulador benchmark agente de IA 2026 | FDE-Gym (arXiv 2610.22350); 2608.10897; Argo-Bench |
| courier customer phone call conversation dataset delivery driver dialogue corpus | Nenhum corpus real de chamada entregador–cliente. Dataset AI-ML-Research/test-data-3 (sintético, não verificado). Taskmaster-1 (pedidos escritos, não entregador) |
| Final 50 Feet urban freight lab delivery residential commercial buildings dwell time dataset | DVN doi:10.7910/DVN/UHYGAW; PacTrans; Diehl (2021); Kim (dissertação sobre dwell) |
| conversas entregador porteiro dataset português atendimento entrega benchmark | Foxy Burger (MattosDev); Weni test-benchmark e agents-benchmark-1.0.0 (sem licença) |
| failed delivery attempts reasons percentage customer not available study last mile first attempt success rate dataset | Fontes comerciais com números conflitantes; não usadas (ver Descartados) |
| apartment building package delivery study concierge access time dwell time smart locker experiment residential | Ranjbari et al. 2023 (TR Part E); Diehl 2021 (tese); Position Imaging e Package Concierge (marketing) |

## Verificações diretas (Passo 2, outras ferramentas)

- GitHub via `gh api`: `meituan/Meituan-INFORMS-TSL-Research-Challenge` (licença NOASSERTION; License.txt lido: CC BY-NC 4.0), `sierra-research/tau2-bench` (MIT, pushed 2026-12-10), `meituan/vitabench` (MIT, último commit 2025-10-17), `Cainiao-AI/LaDe` (404 no GitHub; verificação no Hugging Face), `SimWorld-AI/DeliveryBench` (license null), buscas por `transfer_to_human` em tau2-bench e vitabench (`gh search code`), e buscas de repositórios "food delivery simulator".
- Hugging Face API: `Cainiao-AI/LaDe` (apache-2.0 no card; sha be2cec0; lastModified 2024-05-07), `Cainiao-AI/LaDe-D` (apache-2.0; lastModified 2023-06-22), `MattosDev/foxy-burger-dataset`, `Weni/test-benchmark`, `Weni/agents-benchmark-1.0.0` (sem licença no README), `AI-ML-Research/test-data-3` e `taskmaster1/one_person_dialogs` (sem metadados retornados).
- Kaggle API: `nosbielcs/brazilian-delivery-center` (licenseName "Data files © Original Authors"; lastUpdated 2021-07-12).
- Harvard Dataverse API: doi:10.7910/DVN/UHYGAW (CC0 1.0; quatro arquivos; ids 3544771 a 3544774). Baixados os arquivos 3544771 (metadados), 3544772 (CSV) e 3544773 (TAB) para o diretório de scratch. Amostras copiadas para `samples/`.
- DOI: doi.org/10.55905/rcssv13n6-002 redireciona para revistacaribena.com (artigo 3970, 2024). Lido por WebFetch: 2% de falhas sobre itens vendidos ou transportados; devolução de 7 a 9% em e-commerce.
- PDFs de Meituan (background e suplemento de 15/10/2024) e de UrbanFreightLab (Ranjbari 2023 e Diehl 2021) baixados para scratch e lidos com a ferramenta de leitura de PDF.
- Erro de ferramenta: WebFetch não leu o conteúdo dos PDFs do UrbanFreightLab; por isso eles foram baixados para scratch e lidos como imagem paginada.

## Consultas deliberadamente não repetidas

Os números abaixo já estão catalogados em Q11 ou Q11.1. Estão referenciados pelo ID do brief de origem e não foram pesquisados de novo.

- Mercado de Entregas (índice e boletins de nov/2026), MeuMenu, Kardapi, Cardápio Web, Delivery Direto, Entregas Expressas (todas as páginas de relatórios), Intelipost, Mercado Envios: Q11 e Q11.1.
- ZiBox (abril, agosto e setembro de 2026), ZapLocker, Minha Encomenda, Pro Security, Control iD, Porter, Group Software, Superlógica, uCondo, TownSq: Q11 e Q11.1.
- FMendonca (download de treino e validação), UserSim (results.jsonl, 1.394 sessões BR), VitaBench (tasks_en.json): Q11.1 D18 a D22. Revisão de README desta rodada apenas para capacidades.
- CD Mercado Livre e Guarulhos (Q11.1 D04 e D05), Loggi primeira tentativa (Q11 I0049), Correios e MCom: Q11 e Q11.1.
- INMET, ANP, CET, SPTrans, PBH, SMTR e OSM: Q11 e Q11.1.
- Cebrap/Amobitec, iFood portal, IBGE SIDRA 10257 e 10258, Prosus, Amazon Flex, 99Food, Keeta, Rappi, Uber Envios, Lalamove, Consumidor.gov.br, Olist: Q11 e Q11.1.
- LaDe-D schema e amostra, Amazon Routing Challenge, Olist, Delivery Center nas consultas de Q06 e Q07: referenciados. LaDe foi verificado apenas quanto à licença (cards e API).
- Entregas em edifício já cobertas em Q04 (LaDe trajetória, UJIIndoorLoc, IPIN): não repetidas.

## Downloads não realizados (por licença ou decisão)

- Meituan TSL (CC BY-NC 4.0; sem distribuição a terceiros): apenas bytes iniciais de cada CSV para ler o cabeçalho e o PDF de documentação. Nenhum arquivo de linhas de pedido foi guardado no repositório. A contagem de linhas vem da documentação oficial, não de recálculo.
- Delivery Center (Kaggle; "Data files © Original Authors"; permissão de redistribuição não confirmada): não amostrado nesta rodada. Q11 já leu a cópia local.
- LaDe e LaDe-D: não amostrados. O card diz Apache-2.0, o artigo diz CC BY-NC 4.0. Conflito registrado em Q07; resolver antes de qualquer cópia.
- Foxy Burger, Weni test-benchmark e Weni agents-benchmark: sem licença declarada. Não baixados para o repositório.
- AI-ML-Research/test-data-3: metadados não retornados pela API. Não baixado.
- DeliveryBench: licença null no GitHub. Não baixado.

## Descartados ou não verificados

- "36% das falhas por cliente ausente" (blog de fornecedor, sem fonte primária). Não usado.
- "Primeira tentativa de 93,7% (Reino Unido) e 97,2% (EUA)" (blog de fornecedor, citando Parcel Monitor e eCommerce Germany). Não usado; sem série verificada.
- Statista (Reino Unido, motivos percebidos de 2008 a 2014): percepção de consumidores, não registro de transportadora. Não usado como taxa.
- FreightWaves (8% e até 30% de falha na primeira entrega): fonte de imprensa que cita palestra não localizada. Não usado.
- OneRail (US$ 17,20 por falha): preço de fornecedor, ano e moeda não aplicáveis ao Brasil. Não usado.
- Thesis Universidade de Vaasa 2026 (Delhivery, Índia): só o sumário foi retornado. Não usado.
- Argo-Bench, FDE-Gym, CAMO e LLM-DR: somente resumos de busca. Marcados como "não verificado" nos CSVs onde a informação não foi lida no artigo.
- Repositórios de estudantes FoodDeliverySimulator: licença não verificada por repositório. Não recomendados.
- Grana Certa e outros registros comunitários de Q11.1 sem N publicado: fora desta rodada.
- Fontes de comunicação real em português (chamadas entregador–cliente, entregador–porteiro, despachante–entregador) não encontradas em nenhuma busca. Registradas em gaps.md.
