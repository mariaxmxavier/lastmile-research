# Fontes de dados do LastMile

A pesquisa permite descrever operações brasileiras, examinar episódios de espera e preparar testes com diálogos simulados. Falta uma base que vincule, para a mesma entrega, o repasse efetivamente recebido, a jornada do entregador, a entrada usada no destino e a resolução do incidente. As [12 variáveis do MVP](variables.md) têm, portanto, graus diferentes de cobertura.

## O que as bases brasileiras permitem observar

Os códigos D remetem ao [inventário da Q11](../last30days/briefs/Q11-real-world-delivery-data/datasets.csv) e os códigos DS ao [inventário mínimo da Q11.2](../last30days/briefs/Q11.2-minimal-data/datasets.csv). Cada linha desses arquivos aponta para a fonte original. As condições de uso abaixo refletem o que a pesquisa registrou.

| Fonte e período | Evidência disponível | Limite de uso |
|---|---|---|
| Mercado de Entregas · D09, DS01 · dez/2025 a nov/2026 | Boletins mensais de operações independentes com repasses, distâncias e tempos por recorte. | CC BY 4.0. Citar a fonte e indicar alterações. As tabelas não vinculam distância e repasse de uma mesma corrida nem identificam ganhos por aplicativo. |
| MeuMenu · D10 · 90 dias até 07/10/2026 | Distribuição de pedidos por dia e horário. | Uso com citação admitido. O horário do pedido não informa quando o entregador estava disponível. |
| Delivery Center · D01, DS02 · jan a abr/2021 | Sete CSVs com pedidos, entregas, distâncias, estados e horários operacionais. | Análise interna histórica. Uso comercial e redistribuição pendentes de autorização. Há durações atípicas e faltam repasses e eventos de portaria. |
| Portal de Dados iFood · D21, DS07 · 2022 ao primeiro trimestre de 2026 | Séries agregadas de horas, ganhos por hora e velocidade em rota. | Licença não confirmada. Preservar os critérios de inclusão de cada série. A média não comprova o crédito individual. |
| Cebrap/Amobitec · DS08 · mai/2023 a abr/2024 | Renda bruta por hora efetivamente em entrega na população das associadas. | Licença não confirmada. O recorte reúne aplicativos e exclui parte da jornada disponível. |
| Integrações iFood · D18, DS19 | Documentação de eventos de chegada, expedição e cancelamento. | Acesso contratual com CNPJ, credenciais e homologação. A documentação pública não dá acesso aos pedidos nem cobre conversas e passagem pela portaria. |

## Relatos e etapas de espera

Os estudos sobre [entrega em edifícios](../last30days/briefs/Q04-building-delivery/report.md), [falhas de comunicação](../last30days/briefs/Q05-communication-failures/report.md) e [resolução de incidentes](../last30days/briefs/Q06-incident-resolution/report.md) descrevem situações que podem orientar a coleta. Registrar quem relatou cada fato e como identificou a plataforma. Uma regra publicada pela plataforma descreve o procedimento previsto. Só a evidência do episódio permite avaliar o que ocorreu.

As 13 linhas de [observacoes.csv](../last30days/briefs/03-tempos-de-espera/observacoes.csv) remetem a publicações de terceiros. E09, E10 e E11 descrevem o mesmo episódio sob três perspectivas — acesso, suporte e corrida aberta. Somar as durações contaria intervalos sobrepostos. Manter o vínculo entre as linhas e preservar faixas, estimativas e ressalvas do campo **limite**. A seleção de casos não sustenta médias ou frequências da população.

O [inventário da Q11.1](../last30days/briefs/Q11.1-data-gaps/datasets.csv) também distingue atendimento inicial da portaria remota (D01) e suporte a armários (D02). Esses agregados públicos, sem licença declarada para os registros individuais, não medem a espera até a autorização de entrada ou a entrega da refeição.

## Bases auxiliares e testes

O [catálogo final da Q11.2](../last30days/briefs/Q11.2-final-data-discovery/datasets.csv) detalha os arquivos e as restrições. Os identificadores E desta tabela pertencem a esse catálogo.

| Base | Aplicação e restrições |
|---|---|
| Meituan TSL · E01–E05 | Microdados históricos da China. Consultar as erratas antes de interpretar horários e coordenadas. CC BY-NC 4.0, com agradecimento exigido e redistribuição sujeita a permissão. Excluir do uso comercial. |
| LaDe e LaDe-D · E06–E07 | Eventos e trajetórias na China. A ficha indica Apache-2.0 e o artigo indica CC BY-NC. Suspender uso comercial e redistribuição até esclarecer a divergência. |
| Seattle DVN/UHYGAW · E09–E11 | Observações históricas em edifício comercial, com amostra pequena. O Dataverse indica CC0 1.0. A planilha restringe a identificação de empresas e motoristas. Publicar apenas agregados. |
| FMendonca · E12, DS13 | Conversas sintéticas em português entre cliente e suporte, sob CC BY 4.0. Servem para testar extração e encaminhamento. Uma chamada de ferramenta não comprova resolução na rua. |
| UserSim · DS14 | Sessões simuladas a partir de metadados anonimizados. Licença ausente. Consultar apenas os agregados da pesquisa. |

## Coleta própria e rastreabilidade

Para comparar S01 (referência) e S05 (LastMile), vincular registros autorizados de jornada, extratos e relatos a identificadores internos de destino e entrada. Manter os parâmetros de recompensa e os resultados financeiros em aberto até existir evidência do piloto. A comparação conjunta não separa o efeito das recompensas do efeito da inteligência colaborativa.

- Guardar origem, identificador, data de coleta, data do fato quando conhecida, região, unidade, método, atribuição da plataforma, confiança, lacunas, licença e base de autorização.
- Classificar a evidência como relatada, observada em documento, verificada de forma independente, sintética ou derivada. Preservar o original com acesso restrito e registrar as transformações na cópia analítica.
- Excluir da análise nomes, telefones, rostos, documentos, endereços completos, unidades residenciais, credenciais e códigos de acesso. Registrar consentimento quando aplicável. Sem direitos de uso esclarecidos, manter os dados fora da redistribuição e do treinamento para produção.
