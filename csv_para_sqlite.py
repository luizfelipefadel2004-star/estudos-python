import sqlite3
import csv
from pathlib import Path
from datetime import date
from pprint import pprint

connect = sqlite3.connect("academia.db")
cursor = connect.cursor()

CAMINHO_CSV = Path(__file__).parent / "treinos.csv"

treinos = []
with open(CAMINHO_CSV, "r") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        treinos.append(
            {
                "data": linha["data"],
                "exercicio": linha["exercicio"],
                "carga":int(linha["carga"]),
                "reps": int(linha["reps"]),
            }
        )
pprint(treinos)

#cursor.execute("DROP TABLE IF EXISTS treinos") // adicionei depois o UNIQUE ent tive que refazer a tabela
#criando a tabela treinos
cursor.execute('''             
CREATE TABLE IF NOT EXISTS treinos(
    id INTEGER PRIMARY KEY,
    data TEXT,
    exercicio TEXT,
    carga REAL,
    reps INTEGER,
    UNIQUE(data, exercicio)   
)''')
connect.commit()

cursor.executemany(
"INSERT OR IGNORE INTO treinos (data, exercicio, carga, reps)"
"VALUES (:data, :exercicio, :carga, :reps)",
treinos
)
connect.commit()

#1. carga mais pesada
cursor.execute("""SELECT exercicio, MAX(carga) FROM treinos GROUP BY exercicio """
)
print('1. Carga maxima por exercicio')
for exercicio, peso in cursor.fetchall():
    print(exercicio, int(peso))

#2. Volume
cursor.execute("""SELECT data, SUM(carga*reps) FROM treinos GROUP BY data """
)
print('\n2. Volume (carga x reps) por dia')
for data, volume in cursor.fetchall():
    print(data, int(volume))

#3 cargas maiores que 100
cursor.execute("""SELECT data, exercicio, carga FROM treinos WHERE carga >= 100 """
)
print('\n3. Séries com carga ≥ 100')
for data, exercicio, carga in cursor.fetchall():
    print(data, exercicio, int(carga))

cursor.close()
connect.close()

