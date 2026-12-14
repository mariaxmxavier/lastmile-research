# Lacunas que permanecem após a Q11.2

A [matriz por lacuna](gap-resolution.csv) mantém os 21 IDs da Q11.1 e registra a mudança de status desta rodada. Os parâmetros do simulador estão em [parameter-mapping.csv](parameter-mapping.csv). Esta lista só contém o que ainda bloqueia a calibração ou a avaliação.

## Lacunas sem fonte real

| Lacuna | Situação | Por que não fecha |
|---|---|---|
| Conversa entregador–cliente, entregador–porteiro e entregador–restaurante (G01 a G03; P21) | Nenhum corpus real com os três papéis foi encontrado. Busca por "courier customer phone call dataset", "conversas entregador porteiro" e "delivery driver dialogue corpus" não retornou nada utilizável | Datasets de cliente–agente (FMendonca, Foxy Burger, Weni) não têm papel de entregador. Foxy Burger e Weni não declaram licença |
| Espera do entregador na loja (P03; G17) | Sem evento de chegada em nenhuma fonte | Delivery Center e Meituan registram aceite e coleta, mas não chegada do entregador |
| Frequência por tentativa de cliente ausente, endereço incorreto, acesso negado e interfone (P23; P24) | Sem denominador público por tentativa | Composição de causas existe só para um CD (ML, 2024) e para uma operação de telecom (Guarulhos). A estimativa de 2% da Caribeña usa denominador de itens |
| Tempo de identificação, autorização e abertura de portão (G08; G11) | Sem série pública | Logs de Control iD são contratuais e exigem instalação. Pro Security mede só primeiro atendimento de painel |

## Lacunas com fonte, mas com barreira de uso

| Lacuna | Barreira | Caminho |
|---|---|---|
| Calibração de tempos de pedido e de tentativa com dados chineses (P25; P26) | Meituan TSL: CC BY-NC 4.0, sem distribuição a terceiros, uso não comercial | Uso de referência interna sem cópia de linhas. Para produto comercial, o dado não pode ser usado. Verificar com o Meituan se há licença comercial |
| Delivery Center (P01; P02) | Kaggle "Data files © Original Authors"; redistribuição não confirmada | Validar permissão com o autor antes de guardar amostra |
| LaDe e LaDe-D (E06; E07) | Card Apache-2.0 contra artigo CC BY-NC 4.0 | Resolver o conflito com os autores (Cainiao) antes de uso comercial |
| Final 50 Feet, Ranjbari e Diehl (P09 a P12) | Artigo em revista Elsevier, licença não verificada. Tese de Diehl com "Copyright 2021" do autor (versão PREVIEW lida). Dataset Seattle em CC0, com restrição de identificação de empresa ou motorista | Usar apenas agregados e citar. Dataset Seattle já está em `samples/` |
| DeliveryBench (B03; S05) | Sem licença no GitHub | Pedir autorização aos autores antes de qualquer reuso de código |

## Lacunas que exigem medição de campo

Itens com fonte, mas sem valor brasileiro. Precisam de medição por tentativa com parceiro.

1. Dwell e tempo dentro do prédio no Brasil, por tipo de acesso: portaria humana, interfone, armário e autorização remota (P09; P10). A literatura disponível é de Seattle, 2018 a 2021, com dois prédios.
2. Tempo de identificação, autorização e passagem no portão, por modalidade (G07; G08). Medição direta com geocerca, toque, chamada atendida, comando e sensor de passagem.
3. Recusa e expiração de oferta por entregador, separada de atribuição a terceiro (P04; P05; G16). Mercado de Entregas dá 36.9% de recusa, mas sem a separação de expiração.
4. Espera de pré-pronto, após chegada do entregador (P03; G17). Exige registro de chegada e de pronto no mesmo pedido.
5. Tentativa ordinal, motivo do insucesso e custo incremental por pacote e por pedido (P16; P17; G12; G14). Exige export por tentativa de transportadora ou plataforma.
6. Contexto de chuva e trânsito por loja-hora (G18; G19; G21). INMET cobre a chuva; falta painel loja-hora com zeros e velocidade de moto.

## Cenários que podem ser gerados sem prevalência

Frequência de cada evento deve permanecer como parâmetro experimental, declarado no simulador:

- Fila de portaria, acesso negado, interfone sem resposta, prédio ou portão errado, porteiro autorizado.
- Cliente ausente, localização imprecisa, troca de destinatário, falha de código, chamada ao suporte.
- Reentrega, chuva forte, armário lotado e porta que trava.

Para cada cenário, fixar estado inicial, gatilho, informação de cada papel e resultado esperado. A taxa de cada evento não deve ser atribuída a produção sem medição.

## Dependências que faltam medir

- Tipo de prédio × hora de pico × tipo de veículo × tamanho da carga (dwell; P09 e P10).
- Motivo de falha × tipo de destino × horário × canal de contato (P17; G12).
- Oferta recusada × distância × faixa de ticket × horário (P04; P05).
- Chuva × atraso × loja-hora (G21). Exige painel com zeros e fechamentos.

## Pendências de verificação

- Lidos apenas por resumo de busca, sem leitura do artigo completo: LLM-DR (arXiv 2603.12559), CAMO (arXiv 2604.14691), Argo-Bench (arXiv 2610.02122), 2608.10897 e FDE-Gym (arXiv 2610.22350).
- Valor de 5.6 min para locker em torre comercial de Seattle (N021): vem de resumo de busca, não do PDF.
- Taxa de 2% de falhas (Revista Caribeña): resumo do artigo, sem fonte citada no trecho lido.
- AI-ML-Research/test-data-3: metadados não retornados pela API.
- Licença de UserSim e Cebrap: não declarada (Q11.1 e Q11).
