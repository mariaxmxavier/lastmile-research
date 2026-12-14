# Lacunas da Q11

## Coleta real necessária

| Lacuna | Instrumentação mínima | Denominador e corte |
|---|---|---|
| Atribuição, aceite e recusa | IDs de pedido e oferta, timestamp de criação, atribuição, expiração, recusa ou aceite, plataforma | Todas as ofertas enviadas; pedidos atribuídos separados por modalidade de despacho |
| Preparação e espera | Pedido aceito pela loja, previsão e hora real de prontidão, chegada do entregador, coleta, saída | Pedidos expedidos, com eventos ausentes contabilizados; local, turno, canal, categoria |
| Portaria e interna | Chegada via geocerca, entrada na fila, identificação, autorização, saída da portaria, transferência efetiva e saída do imóvel | Todas as tentativas por tipo de destino e tipo de acesso, com tempos censurados |
| Falhas e devoluções | Tentativa, status causal, conclusão, motivo, nova visita, devolução confirmada, km e tempo adicionais | Todas as primeiras tentativas, ou população em risco de retorno. Separar cancelamento pré-coleta, recusa de oferta e retorno |
| Custos e renda líquida | Recibo, preço ao cliente, subsídio, repasse, gorjeta, bônus, espera paga, odômetro, consumo e manutenção, tempo logado e em serviço | Entregador-dia e hora segundo quatro exposições. Parear coletas e devoluções por tentativa |
| Comunicação | Identificadores pseudonimizados de sessão e tentativa, papel, canal, envios, entregas, primeira resposta, resolução, intenção e escalonamento | Incluir conversas sem resposta e tentativas sem mensagem. Registrar texto ou áudio PT-BR apenas com governança e consentimento apropriados |
| Demanda local e clima | Logs municipais por hora e estabelecimento, chuva por estação, feriados/eventos e cobertura do operador | Painel loja-hora que inclui horas sem pedidos, fechamentos e dias faltantes. Controlar composição para relacionar chuva a demora |
| Velocidade, paradas e km improdutivos | Segmentos com horário de início e fim, odômetro, modal, precisão GPS, paradas, carregamento e retornos | Entregas, trajetos ou jornadas explicitamente separados. Deduplicar movimentação em rotas agrupadas |

## Cenários geráveis sem prevalência empírica

Fila de portaria, acesso negado, interfone sem resposta, prédio ou portão incorreto, porteiro autorizado, cliente ausente, localização imprecisa, troca de destinatário, falha de código, chamada ao suporte, reentrega, chuva forte, armazenamento lotado e porta que trava. Fixar o relógio, estado, gatilho, informação disponível a cada papel e resultado esperado. A frequência escolhida para um teste de cobertura é parâmetro experimental. As linhas observadas da ZiBox permitem testar falha de porta e retirada no seu universo.

## Resultados inconclusivos por plataforma

- **iFood**. Dados operacionais agregados no Prosus, pagamentos históricos na sustentabilidade e eventos no Shipping API autenticado. Portal e release verificados por HTTP. O portal contém agregados de ganho, engajamento, velocidade e alcance. As regras de inclusão da série e da manchete são distintas.
- **99Food e Keeta**. Regras promocionais e páginas operacionais públicas. Séries brasileiras de ganhos efetivos por hora, recusa, tempos e entrega na primeira tentativa continuam sem dados verificáveis nas fontes consultadas.
- **Rappi e Uber Envios**. Busca por páginas brasileiras de operação e resultados. Sem microdados ou séries públicas adequadas encontradas. Preço cotado, fatores de preço e política de disponibilidade têm interpretação própria.
- **Mercado Livre, SPX, Amazon Flex e Lalamove**. Há divulgações financeiras, documentos da rede, regras de remuneração ou cotação. Falta série pública brasileira com tempos realizados, tentativas e custos por parada. SPX fornece indicadores institucionais de infraestrutura. 99Food e Amazon Flex entram somente com regras anunciadas nos recortes correspondentes.
- **Zé Delivery e Delivery Much**. Cebrap inclui o agregador das associadas sem decomposição por plataforma. Ambev e Delivery Much publicam alcance e casos empresariais. Demanda por hora e qualidade por cidade seguem pendentes. A API Delivery Much é um caminho de acesso de parceiros.
- **Sistemas de gestão**. Anota AI oferece relatórios exportáveis, Consumer documenta tempos e status em painel interno, e Intelipost documenta analytics contratual de promessa, realização e ocorrência. A coleta requer parceiro com direito de acesso.
- **Portaria**. Números de retirada do morador, entrega gerenciada e comandos de acesso têm universos diferentes. Falta série vinculando chegada do entregador, identificação, autorização e conclusão. Nenhum corpus conversacional real com os três papéis e desfecho foi confirmado.

[Shipping API](https://developer.ifood.com.br/en-US/docs/food/guides/modules/shipping/outside) · [Delivery Much Developer](https://developer.deliverymuch.com.br/) · [Anota AI](https://anota.ai/ajuda/relatorios/) · [Consumer](https://atualizacoes.consumer.com.br/pdv/anteriores/15.4.2/15.4.2.2/nova-funcionalidade-do-relatorio-meu-delivery) · [Intelipost](https://www.intelipost.com.br/wp-content/uploads/2023/01/INTELIPOST-20230111-MASTER-SERVICE-AGREEMENT.pdf#page=27)


