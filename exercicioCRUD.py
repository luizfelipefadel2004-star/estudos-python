# Exercício - Lista de tarefas com desfazer e refazer
# Música para codar =)
# Everybody wants to rule the world - Tears for fears
# todo = [] -> lista de tarefas
# todo = ['fazer café'] -> Adicionar fazer café
# todo = ['fazer café', 'caminhar'] -> Adicionar caminhar
# desfazer = ['fazer café',] -> Refazer ['caminhar']
# desfazer = [] -> Refazer ['caminhar', 'fazer café']
# refazer = todo ['fazer café']
# refazer = todo ['fazer café', 'caminhar']
import os
import json
CAMINHO_ARQUIVO = 'tarefas.json'

def listar(tarefas):
    print()
    if not tarefas:
        print('Nenhuma tarefa para listar')
        return

    print('Tarefas:')
    for tarefa in tarefas:
        print(f'\t{tarefa}')
    print()


def desfazer(tarefas, tarefas_refazer):
    print()
    if not tarefas:
        print('Nenhuma tarefa para desfazer')
        return

    tarefa = tarefas.pop()
    print(f'{tarefa=} removida da lista de tarefas.')
    tarefas_refazer.append(tarefa)
    print()
    listar(tarefas)


def refazer(tarefas, tarefas_refazer):
    print()
    if not tarefas_refazer:
        print('Nenhuma tarefa para refazer')
        return

    tarefa = tarefas_refazer.pop()
    print(f'{tarefa=} adicionada na lista de tarefas.')
    tarefas.append(tarefa)
    print()
    listar(tarefas)


def adicionar(tarefa, tarefas):
    print()
    tarefa = tarefa.strip()
    if not tarefa:
        print('Você não digitou uma tarefa.')
        return
    print(f'{tarefa=} adicionada na lista de tarefas.')
    tarefas.append(tarefa)
    print()
    listar(tarefas)

def ler(caminho_arquivo):
    dados = []
    try:
      with open("tarefas.json", "r", encoding="utf-8") as f:
        dados = json.load(f)
        print(dados)
    except Exception:
      print("arquivo nao encontrado")
      salvar(dados, caminho_arquivo)
    return dados
      


def salvar(tarefas, caminho_arquivo):
    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=2, ensure_ascii=False)
    print(f"✅ Salvo em {os.path.abspath(caminho_arquivo)}")   # ← debug

tarefas = ler(CAMINHO_ARQUIVO)
tarefas_refazer = []

while True:
    print('Comandos: listar, desfazer, refazer, ler ou salvar')
    tarefa = input('Digite uma tarefa ou comando: ')
    if tarefa == 'sair':
      salvar(tarefas, CAMINHO_ARQUIVO)
      break
    
    comandos = {
      'listar': lambda: listar(tarefas),
      'desfazer': lambda: desfazer(tarefas, tarefas_refazer),
      'refazer': lambda: refazer(tarefas, tarefas_refazer),
      'clear': lambda: os.system('clear'),
      'adicionar': lambda: adicionar(tarefa, tarefas),
      'ler': lambda: ler(CAMINHO_ARQUIVO),
      'salvar': lambda: salvar(tarefas, CAMINHO_ARQUIVO)
    }
    comando = comandos.get(tarefa) if comandos.get(tarefa) is not None else \
    comandos['adicionar']
    comando()

