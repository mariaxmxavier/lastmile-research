# Lacunas operacionais e dados a coletar

A [matriz](gap-resolution.csv) tem os 21 IDs e referências por lacuna. A lista abaixo especifica as medições que ainda bloqueiam a calibração.

| Escopo | Dados mínimos | Exposição |
|---|---|---|
| G01–G04 Comunicação real | attempt_id, message_id, role_from/to, channel, sent_at, delivered_at, read_at, answered_at, call_result, contact_reason, human_escalation e resolution_at | Todas as tentativas, inclusive sem contato. Taxa de resposta por chamada ou sessão explicitamente separadas. Hora de abertura, primeira resposta e resolução diferentes |
| G05–G06 Casos de diálogo | Estado inicial, observações por papel, ferramentas autorizadas, desfechos admissíveis, evidência de resolução e regra de escalonamento | Cenário sintético por família de intenção. Cobertura planejada, sem prevalência atribuída a produção |
| G07–G11 Portaria | Chegada, toque, chamada atendida, início/fim da identificação, autorização, comando, sensor confirmado, passagem e saída. Adicionar handoff pessoa ou armário | Todas as tentativas por modalidade, edifício e turno. Separar retirada posterior. Registrar dados ausentes, indisponibilidade e eventos censurados |
| G12–G15 Falhas e suporte | attempt_number, coleta, status/motivo do insucesso, retorno, nova tentativa, custo incremental, km incremental, reabertura e confirmação do desfecho | Primeiras tentativas para primeira falha. Pacotes/pedidos distintos, com exposição à devolução e tentativas de recuperação |
| G16–G17 Despacho e preparo | offer_id, envio, expiração, aceite, recusa e atribuição a terceiro. Horário previsto e realizado de pronto, chegada do entregador, espera e saída | Oferta enviada e pedido em populações distintas. Censurar eventos ausentes. Espera pré-pronto depende de chegada, não do momento de expedição |
| G18–G21 Contexto, GPS, custos e demanda | estação-hora, malha, timestamp UTC, veículo/modal, carga, odômetro, preço e custo realizado. Painel de pedidos por loja-hora com zeros e cobertura | Estação-hora, trecho, jornada e loja-hora mantidos por chave. Efeitos de chuva, pico e incidentes exigem coortes comparáveis |

O MVP já pode testar portão errado, destinatário ausente, falha de código, interfone sem resposta, autorização parcial, reentrega e transferência para humano com estado inicial e resultado esperados. Testes devem variar tempo de espera e dependências de cenário dentro de valores experimentais declarados. O benchmark sintético e os tempos de suporte de armário têm universos próprios.

