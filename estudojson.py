import json

with open("dados.json") as f:
    dados = json.load(f)

print(dados)              # dict completo
print(dados["teste"])      # acessa como dict
print(type(dados))        # <class 'dict'>