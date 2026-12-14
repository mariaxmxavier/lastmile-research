# Escopo do MVP LastMile

A decisão do piloto é se vale avançar com o pacote S05 para entregadores do iFood, especialmente quem trabalha em vários aplicativos. O resultado principal é a retenção no D30 com atividade verificada. A avaliação também considera ganhos, tempo improdutivo, participação do iFood nas entregas, utilidade dos relatos e margem de contribuição incremental. As definições estão em [Métricas](metrics.md).

## Cinco capacidades prioritárias do S05

A ordem reflete quanto cada capacidade contribui para testar a hipótese e quais dependências cria. As estimativas de esforço e risco são qualitativas. As cinco entram juntas na [comparação com S01](scenarios.md).

| Prioridade | Capacidade e critério de aceite | Impacto esperado | Esforço e principal risco |
|---|---|---|---|
| 1 | **Pagamento adicional por entrega elegível.** O entregador distingue o valor convencional do adicional, acompanha estimativa, aprovação, crédito ou estorno e consegue contestar a decisão por entrega. | Permite verificar se o benefício prometido chegou ao entregador e identificar seu custo. | Alto. Divergências entre conclusão verificada e crédito exigem conciliação e atendimento. |
| 2 | **Progressão Silver, Gold e Platinum.** Ao aderir, o entregador identifica seu nível, período de referência, critérios, benefício aplicável e o que falta para progredir. | Torna a continuidade no programa uma escolha informada. | Médio. Regras ambíguas podem gerar expectativas de pagamento indevido. |
| 3 | **Comparador de ganhos entre plataformas por faixa horária.** O entregador vê a origem, o período e a cobertura dos dados que informou, com separação entre declarações e comprovantes verificados. | Ajuda a escolher onde trabalhar em horários equivalentes. | Alto. Horas simultâneas e extratos incompletos podem distorcer a comparação. Sinalizar quando faltam dados comparáveis. |
| 4 | **Relatos colaborativos.** O entregador registra ou corrige identificação do destino, portaria, entrada, instruções, espera, incidentes e pagamentos por plataforma e horário. Quem consulta vê a data e eventuais divergências. | Permite reaproveitar orientações úteis e investigar atrasos na entrega. | Alto. Informações sensíveis ou vencidas exigem moderação e prazo de validade. |
| 5 | **Extração assistida por IA.** A partir do relato, a IA sugere campos editáveis com fonte, data e confiança. Uma pessoa confirma ou corrige o rascunho antes de sua publicação. | Pode reduzir o esforço de estruturar informações para reutilização. Depende dos campos definidos na prioridade 4. | Alto. Uma inferência incorreta pode parecer confiável. Preservar versões conflitantes e permitir rejeição. |

## Condições para o piloto

- Publicar as [regras de recompensa](reward-program.md), incluindo período, área, critérios de conclusão verificada e de qualidade das contribuições quando aplicáveis, limites e canal de contestação. Velocidade e jornadas excessivas ficam fora dos incentivos.
- Restringir acesso aos relatos originais, remover dados pessoais e códigos de acesso antes do compartilhamento, revisar suspeitas de fraude e retirar de circulação orientações vencidas. Manter a origem acessível à revisão autorizada.
- Definir previamente como observar os dois grupos e como verificar entregas, horas e pagamentos. Valores, limiares de progressão e orçamento permanecem em aberto.

## O que fica fora

Integrações com APIs privadas dependem de acesso ainda sem confirmação. O piloto prevê informações fornecidas pelos participantes e registros autorizados. Navegação, decisões automáticas de segurança e rankings de velocidade ampliariam os riscos sem responder à pergunta do piloto. Garantias de remuneração, novas linhas de negócio e testes isolados de componentes ficam para decisões futuras. Esta etapa se limita ao planejamento, sem implementação ou cálculos financeiros.
