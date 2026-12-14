# Q11.2 | Lacunas que ainda bloqueiam o MVP

A tabela usa os IDs de [simulation-parameters.csv](simulation-parameters.csv) e de [datasets.csv](datasets.csv). As lacunas G01–G21 da [Q11.1](../Q11.1-data-gaps/gaps.md) continuam válidas. Esta lista se limita às seis variáveis, aos cinco cenários e às três métricas da Q11.2.

## Por variável

| Variável | Situação | Por que continua aberta | Como fechar |
|---|---|---|---|
| 1 Distância | Coberta no agregado (P01–P03) e em microdados históricos ou estrangeiros (P04, P05) | O Mercado de Entregas publica mediana e faixas, sem microdados. Os microdados brasileiros são de 2021 e os da Meituan, da China e com uso não comercial | Parceria com uma operadora ou plataforma para exportar km de rota por tentativa. Até lá, amostrar das faixas de P02 |
| 2 Tempo de deslocamento | Coberto no agregado (P06–P09). A dependência da distância existe apenas como proxy internacional (P11) | No Brasil, coleta→entrega inclui últimos metros e espera na ponta. Nenhuma fonte brasileira publica a distribuição conjunta distância×tempo | Recalcular a conjunta nos microdados Delivery Center (P04 × P10) para uso interno. Validar em campo com eventos de chegada à área do destino separados do handoff |
| 3 Remuneração | Coberta para repasse marginal (P12, P13, P15) e para frete conjunto com distância (P14) | Não há repasse por faixa de distância, nem remuneração em insucesso ou retorno | Parceria (extrato por corrida com km e motivo). Até lá, tratar a razão repasse/frete como EXPERIMENTAL_PARAMETER declarado, sem usá-la como dado |
| 4 Tempo de resposta do cliente | **Sem fonte** para medição (P18). Há apenas limites de política (P19), relatos (P20) e latência de suporte como proxy (P21) | Nenhuma base liga aviso→leitura→resposta do cliente a tentativas de entrega de refeição. Novas buscas em 2026-12-14 não encontraram série publicada | Coleta de campo ou parceria com os campos `attempt_id, sent_at, delivered_at, read_at, answered_at, canal` ([Q11.1 G01](../Q11.1-data-gaps/gaps.md)). No simulador, varrer valores censurados nos limites de P19 como EXPERIMENTAL_PARAMETER |
| 5 Espera para acesso | **Sem fonte** para a espera total (P22). Existem o primeiro atendimento da central (P23), um relato de mais de 15 min (P24) e um proxy de Seattle (P25) | Logs de portaria (Porter, Group, Superlógica, uCondo, TownSq, Control iD) são privados e não ligam chegada, autorização e passagem à entrega. Buscas novas sem resultado quantitativo | Parceria com administradora ou portaria remota, com relógio sincronizado por tipo de prédio. Piloto de campo cronometrado em 10–20 condomínios por tipo, incluindo tentativas sem incidente |
| 6 Tipos de incidentes | Há taxonomia (P35) e composições históricas de encomendas (P26, P27). **Probabilidade por tentativa em refeição: sem fonte** (P34) | As frequências públicas usam denominadores condicionais (entre insucessos) ou de encomendas | Export de ocorrências com `attempt_number` e motivo (Q11.1 G12–G13). Rotular uma amostra de tentativas, incluindo as bem-sucedidas |

## Por cenário

| Cenário | O que falta | Caminho |
|---|---|---|
| S1 Entrega normal | Conjunta distância×tempo×repasse brasileira e espera mínima na ponta sem incidente | Delivery Center para a forma da distribuição. Validação em campo para níveis de 2026 |
| S2 Cliente não responde | Distribuição de resposta, taxa de ausência e desfecho após o limite | Campo/parceria. Testes sintéticos com limites de 8 e 10 min |
| S3 Entrada/endereço incorreto | Frequência na chegada e metros/minutos extras entre entradas | Geocodificação contra CNEFE/OSM ([Q04](../Q04-building-delivery/report.md)) e registro do acesso usado |
| S4 Portaria | Espera total por tipo de prédio e taxa de acesso negado | Parceria com portaria remota (logs de chamada + abertura) |
| S5 Não concluída | km e tempo de retorno, remuneração em insucesso e tempo até liberar novas ofertas | Parceria (extrato e eventos de devolução) — Q11.1 G14–G15 |

## Por métrica

| Métrica | Lacuna | Caminho |
|---|---|---|
| Tempo improdutivo por entrega | Os componentes 4 e 5 não têm distribuição. A regra de sobreposição entre relógios existe ([03-tempos-de-espera](../03-tempos-de-espera/report.md)), mas falta medição | O simulador calcula o tempo a partir dos estados. A calibração depende de campo. Reportar sempre a soma de minutos exclusivos e o p90 |
| Taxa de conclusão | O denominador brasileiro de refeição inclui pré-coleta (P29). Primeira tentativa só existe para encomendas (P31) | Definir o denominador como "tentativas que chegaram ao destino". Medir em campo |
| Taxa de resolução correta pela IA | Não existe benchmark de entregador–cliente–portaria. FMendonca e UserSim são cliente–suporte, e VitaBench e tau2-bench não têm esse domínio | Construir um domínio no tau2-bench (MIT) com os cinco cenários, critérios de estado final (DB) e informação comunicada (COMMUNICATE). Rotular manualmente um conjunto de validação |

## Licença e acesso pendentes

- Delivery Center: uso comercial e redistribuição não confirmados. Usar só para análise interna.
- Meituan TSL: CC BY-NC 4.0 com proibição de redistribuição. Servir apenas para pesquisa e para a forma da dependência.
- UserSim: licença não declarada. Usar apenas agregados.
- Portal iFood, Cebrap, Pro Security e ZiBox (blog): licença de reutilização não declarada ou não verificada. Citar com referência.
- Urban Freight Lab/ROSAP: dataset bloqueado (403) na Q11.1, com licença não confirmada.
