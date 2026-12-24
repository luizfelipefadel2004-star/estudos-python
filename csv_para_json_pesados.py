import csv
import os
from pathlib import Path
from datetime import date
import json
from dotenv import load_dotenv

load_dotenv()


data_hoje = date.today()
CAMINHO_CSV = Path(__file__).parent / "treinos.csv"

PASTA_SAIDA = Path(__file__).parent / os.getenv("PASTA_SAIDA", "saida")
PASTA_SAIDA.mkdir(parents=True, exist_ok=True)
CAMINHO_JSON = PASTA_SAIDA / 'pesados.json'

treinos_pesados = []
with open(CAMINHO_CSV, "r") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        a = int(linha["carga"])
        data_treino = date.fromisoformat(linha["data"])
        if a >= 100:
            treinos_pesados.append(
                {
                    "data": linha["data"],
                    "exercicio": linha["exercicio"],
                    "carga": a,
                    "reps": int(linha["reps"]),
                    "dias_desde": (data_hoje - data_treino).days,
                }
            )

with open(CAMINHO_JSON, "w", encoding="utf-8") as f:
    json.dump(treinos_pesados, f, indent=2, ensure_ascii=False)

print(CAMINHO_JSON)
