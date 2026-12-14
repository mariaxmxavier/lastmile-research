# Inteligência colaborativa no destino

No cenário **S05**, o entregador pode consultar uma observação recente sobre o acesso ao destino e, quando estiver parado em segurança, confirmar ou corrigir a informação. A contribuição é voluntária. Em **S01**, o LastMile não coleta nem exibe esses relatos. A hipótese é que reconhecer a entrada certa antes de procurar a portaria reduza o tempo improdutivo. A comparação entre os [cenários](scenarios.md) avalia o conjunto de benefícios de S05 e não permite atribuir um eventual ganho à colaboração isoladamente.

## O que o próximo entregador precisa saber

Imagine que um entregador informe que encontrou a portaria na rua lateral à noite, mas precisou esperar o cliente. A observação contém fatos com usos diferentes.

| Informação | Tratamento no LastMile |
| --- | --- |
| Portaria na rua lateral | Vincular a entrada ao destino correto. Após validação, mostrar a referência, o período observado e a data da última confirmação. |
| Porteiro presente à noite | Limitar a informação ao horário observado. A presença do porteiro não autoriza a entrada nem a entrega da refeição a terceiros. |
| Espera pelo cliente | Registrar a etapa e os marcos informados. Deixar em aberto se a mensagem chegou, se foi lida e por que houve demora. |
| Pagamento informado pela entrega | Separar o valor declarado por plataforma e faixa horária do crédito comprovado. Excluir valores individuais da nota sobre o destino. |

Uma nota possível, após confirmação, seria **“Portaria na rua lateral. Observação confirmada à noite em 12/12. Recebimento pela portaria sem confirmação.”** O exemplo é ilustrativo. A orientação específica do pedido e as regras locais continuam valendo. O [MVP](mvp-scope.md) não inclui navegação, autorização de acesso nem resolução automática de incidentes.

## Como um relato volta a ser útil

1. **Registrar.** O entregador indica o destino, a entrada ou ponto de entrega, o que observou e quando. Pode informar espera, incidente, instrução de entrega, plataforma e faixa horária conforme o caso. Campos desconhecidos ficam em aberto. A coleta usa contribuições consentidas e registros próprios autorizados, sem depender de APIs privadas.
2. **Extrair e revisar.** A IA propõe campos para o entregador conferir. Cada afirmação mantém a referência à fonte protegida, a data do evento separada da data do envio, a precisão do local, o grau de confiança da extração e o estado de revisão. A confirmação de que a IA leu corretamente o relato ainda deixa o fato como declarado.
3. **Identificar a entrada.** Um endereço pode ter vários acessos. Se houver dúvida entre dois prédios ou portões, manter o vínculo como candidato ou sem correspondência. Só publicar a nota quando for possível identificar o acesso sem pedir dados do morador.
4. **Validar e exibir.** Exigir revisão humana ou confirmação independente para informações que possam mudar a conduta no destino. Exibir apenas a nota pertinente antes do deslocamento ou em parada segura. A IA não pode atestar permissões, regras da plataforma, incidentes ou pagamentos.
5. **Atualizar.** Quem usou a nota pode confirmar, corrigir ou indicar que ela perdeu a validade. A confirmação renova somente o campo observado. Se a portaria mudou, manter as versões divergentes para revisão e suspender a orientação contestada. Uma nova consulta, por si só, não renova o registro.

O ciclo depende de outro entregador passar pelo mesmo acesso e reconhecer a utilidade da nota. Sem confirmação recente, o LastMile deve deixar claro que falta informação. O piloto precisa definir a validade por tipo de observação, pois a localização de uma guarita e seu horário de atendimento podem mudar em ritmos diferentes. Convites, indicações premiadas e compartilhamento público ficam fora do escopo.

## Privacidade, qualidade e fraude

**Antes de guardar o relato**, remover códigos de acesso, PINs, nomes, telefones, documentos, rostos, apartamentos e complementos residenciais privados. Descartar relatos que dependam desses dados para ter utilidade. A referência à origem deve permitir auditoria sem reproduzir segredos em análises ou treinamento. Usar identificadores pseudônimos, restringir o acesso aos registros e ao destino exato, limitar o prazo de retenção e permitir denúncia, correção e exclusão.

**Ao avaliar a contribuição**, considerar utilidade confirmada, precisão, atualidade e confirmação independente conforme o [programa de recompensas](reward-program.md). Repetir a mesma observação não constitui confirmação independente. Volume, velocidade, entrada em área restrita e divulgação de códigos nunca dão direito a recompensa.

**Quando houver suspeita de fraude**, encaminhar duplicatas, relatos incompatíveis e confirmações coordenadas para revisão. Separar a análise da recompensa da análise de segurança. Se uma conta sob suspeita informar que uma entrada foi interditada, suspender a orientação potencialmente perigosa enquanto a equipe verifica o caso. Exigir revisão humana e permitir contestação antes de negar a recompensa ou remover em definitivo uma informação validada.

## O que a pesquisa permite concluir

- [Q04 sobre acesso](../last30days/briefs/Q04-building-delivery/gaps.md) distingue chegada ao endereço, identificação da entrada, liberação e entrega física. Faltam registros brasileiros que conectem essas etapas. Os [13 relatos de espera](../last30days/briefs/03-tempos-de-espera/observacoes.csv) têm intervalos distintos e por vezes sobrepostos. Preservar fonte, data, precisão geográfica, etapa e incerteza sobre a plataforma. A amostra não sustenta médias nem comparações entre plataformas.
- [Q05 sobre comunicação](../last30days/briefs/Q05-communication-failures/gaps.md), [Q06 sobre resolução](../last30days/briefs/Q06-incident-resolution/gaps.md) e [Q07 sobre falhas](../last30days/briefs/Q07-delivery-failure-prediction/gaps.md) mostram por que é preciso distinguir tentativa de contato, resposta útil, encerramento do chamado, entrega física e repasse. Um evento digital isolado não comprova os demais.
- [Q08 sobre soluções existentes](../last30days/briefs/Q08-existing-solutions/report.md) descreve suporte a ocorrências e históricos de espera na coleta. A hipótese específica do LastMile é que uma observação verificável sobre a entrada ajude antes que seja necessário abrir um chamado.
- As lacunas de [Q11](../last30days/briefs/Q11-real-world-delivery-data/gaps.md), [Q11.1](../last30days/briefs/Q11.1-data-gaps/gaps.md) e [Q11.2](../last30days/briefs/Q11.2-final-data-discovery/gaps.md) impedem generalizar os tempos de acesso e a frequência de incidentes em entregas de refeições.

## Perguntas para o piloto

Junto às [métricas do produto](metrics.md), verificar em campo quais notas ajudaram a localizar a entrada, quais envelheceram e se a participação criou pressão para usar o celular em movimento. Em uma amostra consentida e anotada manualmente, comparar o relato com os campos sugeridos pela IA e com a versão revisada. Procurar especialmente troca de portões, horários generalizados e permissões inventadas. Se a equipe não conseguir distinguir os acessos sem expor o morador, manter a nota fora de exibição.
