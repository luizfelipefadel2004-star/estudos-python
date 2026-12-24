Repositório dos meus estudos de Python e SQL rumo a AI Analyst.

## O que tem aqui
| Arquivo | O que faz | Conceitos |
|---|---|---|
| exercicioCRUD.py | lista de tarefas com desfazer/refazer salva em JSON | funções, dict de comandos, json, tratamento de erro, backup |
| csv_para_json_pesados.py | filtra treinos pesados de um CSV, calcula dias desde o treino e salva em JSON | csv, datetime, pathlib, .env |
| csv_para_sqlite.py | carrega treinos de um CSV num SQLite e responde 3 perguntas com SQL | sqlite3, executemany, placeholders, UNIQUE + INSERT OR IGNORE, GROUP BY |
| extrair_treino.py | lê anotações de treino em texto livre, extrai séries com a API do Claude em JSON, valida e compara com um gabarito | API Claude, system prompt, json.loads, validação, set (alucinação × omissão) |

## Como rodar
1. python -m venv venv
2. ativar o venv
3. pip install -r requirements.txt
4. copiar .env.example para .env e preencher

## Aprendizados

**Python**
- Comprehensions são o `SELECT ... FROM ... WHERE` do Python: `[carga * 1.1 for carga in cargas if carga >= 60]`.
- `b = a` não copia a lista: os dois nomes apontam para o mesmo objeto. `a.copy()` faz cópia rasa; `deepcopy` copia listas aninhadas.
- `*args` junta argumentos numa tupla; `**kwargs` junta argumentos nomeados num dict.
- `f"{x:.1f}"` serve para **mostrar**; para **guardar** o número arredondado, `round(x, 1)`.

**Arquivos e ambiente**
- `csv.DictReader` lê tudo como **string**: converter com `int()` antes de comparar.
- Espaço depois da vírgula no CSV vira parte da chave (`' carga'` ≠ `'carga'`).
- `Path(__file__).parent` deixa o script independente da pasta de onde ele roda; `mkdir(parents=True, exist_ok=True)` cria a pasta sem erro.
- Segredos ficam no `.env` (fora do Git), lidos com `python-dotenv` + `os.getenv`, com valor padrão.
- No PowerShell, `pip freeze > requirements.txt` salva em UTF-16; usar `Out-File -Encoding utf8`.

**Tratamento de erros**
- `except Exception` engole qualquer erro e pode apagar dados em silêncio. Capturar a exceção específica (`FileNotFoundError`, `JSONDecodeError`) e deixar o inesperado quebrar ("falhe alto").
- Arquivo corrompido → fazer backup (`.bak`) antes de sobrescrever.

**SQL e SQLite**
- Placeholders (`?` ou `:nome`) em vez de f-string no SQL → evita SQL injection.
- Sem `commit()`, nada é salvo.
- Rodar um script de carga duas vezes duplica as linhas → `UNIQUE` + `INSERT OR IGNORE`.
- **Modelagem:** `UNIQUE(data, exercicio)` descartava em silêncio a 2ª série do mesmo exercício. A pergunta certa é "o que torna uma linha única?" (resposta: número da série ou timestamp).
- LEFT JOIN + `IS NULL` encontra o que existe em A e não em B; self join compara linhas da mesma tabela.
- `COUNT(condição)` conta tudo que não é nulo; para contar só quando a condição é verdadeira, `SUM(CASE WHEN ...)`.

**Git**
- `commit` = save local; `push` = enviar os saves para o GitHub; `branch` = linha paralela de saves.
- Commits pequenos (uma mudança que funciona), push no fim de cada sessão.