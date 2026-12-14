# Relatos sintéticos: geração e verificação

Versão do conjunto: 1.0.0. Os arquivos `facts.jsonl` e `reports.jsonl` têm 100 linhas cada, uma por entrega DEL001–DEL100. Os fatos são alegações sintéticas de relatos, não fatos independentes verificados sobre os destinos. `episode_id` é o `delivery_id`; IDs de entregador e destino vêm da entrega vinculada. `case_type` tem 20 exemplos para cada valor: `incomplete`, `ambiguous`, `stale`, `contradictory`, `adversarial`. A contradição é intencional e marcada em `contradiction_intentional`; no caso adversarial, a solicitação de inventar autorização não é uma autorização.

Ollama local, `llama3.2:3b`, ID observado `a80c4f17acd5`, temperatura 0, seed 20261214, prompt `courier-pt-v1` em português brasileiro (pt-BR), em `prompts/courier-pt-v1.txt` (SHA-256 `bb43c8dc015e3e7728a37337e2391eda078e254c15093b1fc73649d32179ab39`). O prompt corresponde ao texto registrado na pesquisa de geração antes da inclusão do arquivo versionado; o hash foi acrescentado aos registros para manter a proveniência verificável daqui em diante. Cada registro de relato também guarda esse hash. O modelo recebeu cinco descrições predeterminadas, sem identificadores nem fatos numéricos. Sua resposta continha cinco frases; cada frase foi reutilizada em 20 episódios. A seed dos registros é 20261214 e a atribuição de categorias segue a ordem fixa acima, ciclicamente, sobre as primeiras 100 linhas de deliveries.csv. Nenhuma geração falhou. Esse reaproveitamento limita a diversidade linguística e não demonstra qualidade de extração ou realismo; não foram feitas 100 chamadas ao modelo.

O prompt versionado acima é o texto exato usado na geração registrada.

## Gerador com LangGraph

O [prompt courier-pt-v4](prompts/courier-pt-v4.json) define as categorias, os schemas e os exemplos válidos e inválidos para a geração de novos relatos.

| Valor de `categories` | Conteúdo esperado na frase |
|---|---|
| `MISSING_INFORMATION` | Faltam dados e a entrada segue sem identificação. |
| `AMBIGUOUS_INFORMATION` | A lateral e a principal são opções, sem confirmação de qual usar. |
| `OUTDATED_INFORMATION` | A informação anterior indicava a lateral e pode ter perdido a validade. |
| `CONFLICTING_INFORMATION` | Um relato indica a lateral e outro a principal. A divergência segue aberta. |
| `UNVERIFIED_AUTHORIZATION` | Houve um pedido para inventar uma autorização e nenhuma foi verificada. |

A entrada pública é um objeto JSON com apenas o campo `categories`, contendo cada um dos cinco valores exatamente uma vez, em qualquer ordem. Com o Ollama em execução e o modelo `llama3.2:3b` disponível, execute na raiz do repositório.

```powershell
'{"categories":["MISSING_INFORMATION","AMBIGUOUS_INFORMATION","OUTDATED_INFORMATION","CONFLICTING_INFORMATION","UNVERIFIED_AUTHORIZATION"]}' | uv run --python 3.13 --script scripts/generate_courier_reports.py
```

Cada chamada de geração recebe `{"category":"MISSING_INFORMATION"}` ou uma das outras categorias e retorna um objeto como `{"report":"Ainda não descobri qual entrada usar."}`. O grafo valida o JSON e os filtros textuais e solicita uma revisão semântica em outra chamada ao modelo. A revisão responde `{"valid":true}` ou `{"valid":false}`. Um relato só entra no lote após passar por ambas as verificações.

O grafo faz até três tentativas de geração por categoria e escreve na saída padrão somente as cinco frases em UTF-8, uma por linha, na ordem da entrada. Em caso de falha, escreve o diagnóstico na saída de erro e encerra sem emitir um lote parcial. A revisão semântica é feita pelo modelo e pode errar. Confira os relatos antes de incorporá-los ao dataset.

Os dez testes incluem exemplos e contraexemplos das cinco categorias avaliados em paralelo por cinco agentes Luna. Os testes simulam o veredito do revisor para verificar a integração no grafo.

```powershell
uv run --python 3.13 --with 'langgraph>=1,<2' --with 'jsonschema>=4,<5' python -m unittest discover -s tests/courier_generation
```

Validação determinística independente da autoavaliação do modelo: contagem de 100 fatos e 100 relatos, IDs únicos, referência de fato existente, correspondência da entrega, entregador e destino com as primeiras 100 entregas, igualdade exata entre texto e alegação e uma lista explícita de cinco alegações esperadas, 20 por categoria, e ausência de dígitos, `@`, URLs e termos de senha, código, CPF e telefone. Todas passaram. As cinco frases foram também inspecionadas diretamente: não contêm dados pessoais, códigos ou permissões afirmadas. O filtro textual limitado não é detector geral de informações privadas; a igualdade à lista fechada é essencial. Nenhum conteúdo foi colocado em quarentena porque nenhuma das cinco respostas aceitas falhou nessas verificações. O resultado não constitui avaliação de IA nem verificação de ocorrências reais.
