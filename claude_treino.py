import json, os
from pathlib import Path
from dotenv import load_dotenv
import anthropic

load_dotenv()
# 1. ler json

treino = [] #dict
CAMINHO_JSON = Path(__file__).parent / "saida" / "pesados.json"
with open(CAMINHO_JSON, "r", encoding="utf-8") as f:
    treino = json.load(f)

treino_str = json.dumps(treino, indent=2, ensure_ascii=False) #str
prompt = f"Analise esses treinos em 3 linhas:\n\n{treino_str}"

# 2. criar client
client = anthropic.Anthropic()
# 3. chamar API

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    system="Voce é um personal trainer, focado na hipertrofia de atletas naturais.",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

# 4. printar
if response.stop_reason != "end_turn":
    print(f"⚠️ {response.stop_reason}")

achou_texto = False

for block in response.content:
    if block.type == "text":
        print(block.text)
        achou_texto = True

if achou_texto == False:
    print("⚠️ Nenhum texto na resposta. Aumente o max_tokens.")

# tokens
entrada = response.usage.input_tokens
saida = response.usage.output_tokens

print(f"\nTokens entrada: {entrada}")
print(f"Tokens saída: {saida}")

# custo (Haiku: $0.10/1M input, $0.50/1M output)
custo = (entrada * 0.10 + saida * 0.50) / 1_000_000
print(f"Custo: US$ {custo:.6f}")