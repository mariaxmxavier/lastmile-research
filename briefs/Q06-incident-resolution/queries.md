# Q06 · Consultas e seleção

A janela brasileira de problemas foi de 14/12/2025 até 13/12/2026. Procurou-se a data da ocorrência quando publicada e, na ausência dela, a data da primeira postagem. Regras documentadas sem versão explícita aparecem como consulta no corte. Bases e artigos metodológicos podem ser anteriores. A pesquisa priorizou fontes operacionais e pesquisou os oito produtos individualmente. Os briefs 01, 02 e 03 orientaram seleção de plataformas, fontes e fronteiras dos eventos. Os principais casos foram reabertos e a geografia foi recuperada da página quando disponível.

## Motor last30days

A skill v4.10.0 foi lida na instalação do repositório. Configuração selecionada em `.config/last30days` a partir da raiz. O `.env` já existia. Foi usado Python 3.14 validado, WebSearch nativo habilitado, fonte local, Reddit público e sem cookies de navegador. X não possuía backend habilitado. O diagnóstico precedeu a execução. O diretório único de trabalho foi obtido com `--resolve-save-dir`, apontando para uma pasta temporária exclusiva desta consulta.

```text
last30days.py "Resolucao de incidentes de entregadores de refeicoes e encomendas no Brasil"
  --days 365 --as-of 2026-12-13 --emit=compact --plan -
  --save-dir=<saída exata do resolvedor>
  --subreddits=ifood,deliverybrasil,saopaulo,brasil --no-browser-cookies
```

Plano externo em JSON por stdin. Intenção factual, recência balanceada, sem modo de agrupamento. Quatro sondagens propostas e as duas primeiras confirmadas no log como executadas.

| Sondagem | Busca | Fontes propostas |
|---|---|---|
| primary | entregador Brasil suporte pedido cancelado iFood 99Food Keeta Rappi | Reddit, GitHub, HN, Polymarket |
| parcel | entregador Brasil Uber Envios Mercado Livre Envios Extra Amazon Flex Shopee SPX devolucao | Reddit, GitHub |
| appeal | motoboy iFood 99Food Keeta Rappi suporte bloqueio pagamento | Reddit |
| record | entregador Amazon Flex Shopee SPX Mercado Livre Envios Extra Uber Envios rota falha repasse | Reddit |

## WebSearch PT-BR

| Termos de consulta usados | Seleção ou retorno |
|---|---|
| `iFood entregador rota de devolução cliente não localizado cancelado após coleta código cliente espera ajuda`, `site:entregador.ifood.com.br taxa de espera desalocar`, `iFood suporte entregador atendimento humano contestação bloqueio`, `site:reclameaqui.com.br/ifood entregador suporte rota devolução repasse cancelamento 2026` | Reportagem com posicionamento, relatório institucional, reclamação de rota +Entregas com resposta. Documentação de logística/analytics para eventos de loja. |
| `99Food entregador cliente não localizado devolução cancelamento pedido suporte site:99app.com`, `99Food termos de uso entregadores parceiros cancelamento desativação pagamento 99app`, `99food entregador suspensa por cancelamento antes da coleta` | Política de consumidor, termos do parceiro, relato Brasília, contestação com decisão. Resultados 99Entrega ficaram fora da regra de 99Food. |
| `Keeta Brasil entregador cliente ausente cancelamento suporte pagamento bloqueio`, `Keeta parceiros entregador bloqueado suporte site:reclameaqui.com.br/keeta-parceiros`, `Keeta entregador Santos suporte 2026 recife fortaleza aplicativo`, `site:api-docs.mykeeta.com order cancellation reason codes` | Caso com réplica/avaliação de Guarulhos, sobre automação em Santos, centro presencial e API OpenDelivery. Reportagem da estreia em Santos em 10/11/2025 fora da janela dos incidentes. |
| `Rappi Brasil entregador ausência cliente retorno pedido suporte`, `Rappi Brasil entregador termos condições devolução pedido Soy Rappi suporte dívida`, `entregador rappi múltiplas coletas gasolina` | Termos e relato bilateral de Curitiba. Consumidor cobrado por cancelamento excluído como caso de entregador. |
| `Uber Envios Brasil destinatário não encontrado devolver taxa PIN site:help.uber.com`, `Uber Envios resposta suporte motorista devolução Uber Flash site:reclameaqui.com.br/uber motorista taxa retorno` | Ajuda do prestador e termos, caso PB e pista de taxa recebida com conta em disputa. Reclamações de remetentes ajudaram a identificar papéis e divergências. |
| `Mercado Livre Envios Extra pacotes não entregues devolver app percurso ajuda motorista`, `site:developers.mercadolivre.com.br pt-br devolucoes claims returns API motivo reembolso shipment statuses receiver absent` | Caso de Sumaré e taxonomia oficial. A documentação de Flex não foi projetada sobre o Extra. |
| `Amazon Flex Brasil parceiro entrega devolver pacote cliente ausente motivo site:flex.amazon.com.br`, `site:reclameaqui.com.br/amazon amazon flex entregador pacote devolução pagamento bloqueio 2026` | FAQ BR detalhada, sem evento recente com conta local comprovadamente vinculada à empresa. |
| `Shopee SPX motorista parceiro site:spx.com.br/br/driver repasse suporte`, `site:help.shopee.com.br SPX motorista devolução insucesso entregas`, `Shopee entregador SPX destinatário ausente devolução comprovante entrega entregador` | Programa SPX, caso Nova Friburgo e pista Osasco; fluxo oficial de destinatário ausente sem validação. |
| `entregador iFood 99Food Keeta Rappi suporte cancelado após coleta reddit 2026 Brasil`, `entregadores aplicativos suporte automatizado bloqueio São Paulo Recife Salvador Belém Brasília Porto Alegre pesquisa motoboys 2026`, `Fairwork Brazil iFood Rappi 99 management appeal` | Discussão comunitária frequentemente de consumidor. GTT Brasil, imprensa e Fairwork entregam contexto. Sem inferir taxas de incidentes. |

## Bases e métodos de verificação

- `dataset registros pedidos cancelamento entregador delivery Brasil Consumidor gov dados abertos Reclame Aqui Olist Ifood incidentes`, `BR complaint dataset customer service tickets Portuguese Consumidor gov Zenodo HuggingFace`, `ConsumerBR 18022568 research license`. Cruzaram portais, ACL e dados de Hugging Face, Zenodo e GitHub.
- `Brazilian Delivery Center nosbielcs Kaggle orders fields cancellation`, `olist brazilian ecommerce license CC BY NC 99441`. API Kaggle v1 de download e de metadados. ZIP aberto em memória, arquivos CSV contados pelo parser, com categorias do status de pedido.
- `failed delivery Brazil dataset delivery attempts failure Loggi BUD Olist unsuccessful last-mile dataset benchmark LaDe Amazon simulation OR-Tools`, `benchmark last mile delivery failed delivery attempts dataset delivery exceptions Amazon MLP LaDe Brazil Olist package code returns open data`. Checaram documentação e objetos AWS; Hugging Face tree, download e `datasets-server/first-rows` e `size`; repositório/fork e S3 da Loggi; documentação e exemplo OR-Tools.
- Catálogos amplos foram pesquisados com termos de tickets, reclamações, devoluções e telemetria. Para os produtos sem dataset próprio achado, testaram-se portais oficiais e APIs autorizadas. O levantamento não consultou credenciais privadas, servidores de produção nem grupo fechado. Não foram baixados binários de apps nem históricos pessoais.
- Foi registrada uma linha por evidência categorizada. Dinheiro, data e UF vêm da fonte individual quando identificados. Casos de plataforma homônima ou acesso parcial permanecem marcados. Políticas, testemunhos, respostas públicas e APIs têm pesos e usos distintos. A lista não foi amostrada probabilisticamente.
