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
    listar(tarefas)


def refazer(tarefas, tarefas_refazer):
    print()
    if not tarefas_refazer:
        print('Nenhuma tarefa para refazer')
        return

    tarefa = tarefas_refazer.pop()
    print(f'{tarefa=} adicionada na lista de tarefas.')
    tarefas.append(tarefa)
    listar(tarefas)


def adicionar(tarefa, tarefas, tarefas_refazer):
    print()
    tarefa = tarefa.strip()
    if not tarefa:
        print('Você não digitou uma tarefa.')
        return
    print(f'{tarefa=} adicionada na lista de tarefas.')
    tarefas.append(tarefa)
    tarefas_refazer.clear()  # ação nova: não sobra nada para refazer
    listar(tarefas)


def ler(caminho_arquivo):
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print('Arquivo não existe, criando um novo.')
        salvar([], caminho_arquivo)
        return []
    except json.JSONDecodeError:
        backup = caminho_arquivo + '.bak'
        os.replace(caminho_arquivo, backup)
        print(f'Arquivo corrompido! Backup salvo em {backup}. Começando do zero.')
        return []
    # qualquer outro erro: o programa quebra e mostra o traceback ("falhe alto")


def recarregar(tarefas, tarefas_refazer, caminho_arquivo):
    tarefas[:] = ler(caminho_arquivo)  # troca o conteúdo da MESMA lista
    tarefas_refazer.clear()
    listar(tarefas)


def salvar(tarefas, caminho_arquivo):
    with open(caminho_arquivo, 'w', encoding='utf-8') as f:
        json.dump(tarefas, f, indent=2, ensure_ascii=False)
    print(f'Salvo em {caminho_arquivo}')


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


tarefas = ler(CAMINHO_ARQUIVO)
tarefas_refazer = []

while True:
    print('Comandos: listar, desfazer, refazer, ler, salvar, clear, sair')
    tarefa = input('Digite uma tarefa ou comando: ')

    if tarefa == 'sair':
        salvar(tarefas, CAMINHO_ARQUIVO)
        break

    comandos = {
        'listar': lambda: listar(tarefas),
        'desfazer': lambda: desfazer(tarefas, tarefas_refazer),
        'refazer': lambda: refazer(tarefas, tarefas_refazer),
        'clear': limpar_tela,
        'adicionar': lambda: adicionar(tarefa, tarefas, tarefas_refazer),
        'ler': lambda: recarregar(tarefas, tarefas_refazer, CAMINHO_ARQUIVO),
        'salvar': lambda: salvar(tarefas, CAMINHO_ARQUIVO),
    }
    comando = comandos.get(tarefa, comandos['adicionar'])
    comando()
