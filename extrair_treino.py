import json
from pathlib import Path
from dotenv import load_dotenv
import anthropic
from datetime import date, timedelta

load_dotenv()
data_hoje = date.today()

 


def validar(dados):
    data_hoje = date.today()
    validade = True

    # ---- validar DATA ----
    if "data" not in dados:
        print("⚠️ falta o campo 'data'")
        validade = False
    elif not isinstance(dados["data"], str):
        print("⚠️ 'data' não é string")
        validade = False
    else:
        try:
            data_treino = date.fromisoformat(dados["data"])   # 🐛1 fix
        except ValueError:
            print(f"⚠️ 'data' em formato inválido: {dados['data']}")
            validade = False
        else:                                                  # 🐛2 fix
            delta = data_hoje - data_treino
            if delta < timedelta(0):
                print(f"⚠️ data no futuro: {dados['data']}")
                validade = False
            elif delta > timedelta(days=365):
                print(f"⚠️ data há mais de 1 ano: {dados['data']}")
                validade = False

    # ---- validar SERIES ----                                
    if "series" not in dados:
        print("⚠️ falta o campo 'series'")
        validade = False
    elif not isinstance(dados["series"], list):
        print("⚠️ 'series' não é lista")
        validade = False
    else:
        for item in dados["series"]:
            if not isinstance(item.get("exercicio"), str):
                print(f"exercicio não é str: {item}")
                validade = False

            if not isinstance(item.get("series"), int):
                print(f"series não é int: {item}")
                validade = False
            elif item["series"] <= 0:
                print(f"series deve ser > 0: {item}")
                validade = False

            if not isinstance(item.get("reps"), int):
                print(f"reps não é int: {item}")
                validade = False
            elif item["reps"] <= 0:
                print(f"reps deve ser > 0: {item}")
                validade = False

            if not isinstance(item.get("carga_kg"), (int, float)):
                print(f"carga_kg não é número: {item}")
                validade = False
            elif item["carga_kg"] <= 0:
                print(f"carga_kg deve ser > 0: {item}")
                validade = False

    return validade




# leitura do arquivo txt
GABARITO = {"leg press", "cadeira extensora", "panturrilha em pé"}                            
CAMINHO_TXT = Path(__file__).parent / "treino2.txt"
with open(CAMINHO_TXT, "r", encoding="utf-8") as f:
    texto = f.read()

# criar o client
client = anthropic.Anthropic()
# criar um prompt adequado
system_prompt = """Você é um parser de treinos. Extrai dados estruturados.

REGRAS:
- Extrair APENAS exercícios REALIZADOS (com reps e carga)
- Ignorar exercícios não realizados e exercicios citados mas que nao possuem repeticoes ou cargas relacionadas(ignorar tambem exercicios na qual as repeticoes sao ate a falha ou peso com peso corporal)
- Sempre utilizar o nome do exercicio da forma que se foi escrito no texto
- Se tiver exercicios unilaterais (como por exemplo fiz rosca martelo 3 series 8 reps cada braco) contabilizar as series e repeticoes de apenas um dos bracos
- Retornar APENAS JSON válido, sem texto antes/depois, sem markdown
- Caso ele nao tenha passado o ano da data utilize APENAS ano da data passado junto com o texto
- Caso a data fique no futuro utilize o ano anterior a ela 
FORMATO:
{
  "data": "YYYY-MM-DD",
  "series": [
    {"exercicio": "nome","series": 3, "reps": 8, "carga_kg": 80}
  ]
}"""

user_prompt = f"TEXTO DO TREINO:\n{texto}\n data atual: {data_hoje}"

# chamar a API

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    system=system_prompt,
    messages=[{"role": "user", "content": user_prompt}],
)

# saida

if response.stop_reason != "end_turn":
    print(f"⚠️ {response.stop_reason}")

achou_texto = False
texto_json = None
for block in response.content:
    if block.type == "text":
        texto_json = block.text
        achou_texto = True
        break

if achou_texto == False:
    print("⚠️ Nenhum texto na resposta. Aumente o max_tokens.")

if texto_json is None:
    print("⚠️ Modelo não retornou texto")
    exit()  # ← precisa parar aqui


try:
    dados = json.loads(texto_json)
except json.JSONDecodeError as e:
    print(f"JSON inválido: {e}")
    print(f"Recebido: {texto_json}")
    exit()  # para o script

CAMINHO = Path(__file__).parent / "saida" / "treino_extraido2.json"
CAMINHO.parent.mkdir(parents=True, exist_ok=True)

if validar(dados):
    extraidos = {item["exercicio"].lower() for item in dados["series"]}
    omissoes    = GABARITO - extraidos
    alucinacoes = extraidos - GABARITO

    if omissoes:
        print(f"⚠️ omissões: {omissoes}")
    if alucinacoes:
        print(f"⚠️ alucinações: {alucinacoes}")
    if not omissoes and not alucinacoes:
        print("✅ extração bate com o gabarito")

    with open(CAMINHO, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)
else:
    print("❌ JSON inválido, não foi salvo")
