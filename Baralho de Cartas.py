#Crie um código que simule um baralho de cartas
#O codigo deve conter as seguintes funções

#gerar_baralho: retorna um baralho novo.  Parâmetros da função.
# definem quantas cópias retornar (1 baralho, 2 baralhios, etc) e se o baralho deve ser embaralhado ou não.
#Se o baralkho deve conter coringas, e se deve ser embaralhado antes de ser retornado.

#mostrar_baralho ->: exibe a quantidade de cartas no baralho e mostra quais são

#dar_as_cartas -> distribui as cartas do baralho entre X jogadores
#de forma que cada jogador recebe uma quantidade Y de cartas
#mostar_jogadores -> exbibe a quantidade de cartas na mão de cada jogador
#cada jogador e mostra quais são

# A partir dessas funções, o c´ódigo deve:
#1 gerar o baralho e exibir o baralho gerado
#2 dar as cartas para os jogadores 
#3 exibir o baralho após as cartas terem sido distribuidas
#4 exibir a mão de cada jogador

#Dica 1: utilize aos símbolos  ♠♥♦♣ para representar os naipes das cartas
#Dica 2: utilize a função random.shuffle() para embaralhar o baralho

import random

def gerar_baralho(num_baralhos, incluir_coringas=False, embaralhar=True):
    naipes = ['♠', '♥', '♦', '♣']
    cartas = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    baralho = []

    for _ in range(num_baralhos):
        for naipe in naipes:
            for carta in cartas:
                baralho.append((carta, naipe))
        if incluir_coringas:
            baralho.extend([('Coringa', ''), ('Coringa', '')])

    if embaralhar:
        random.shuffle(baralho)

    return baralho

def mostrar_baralho(baralho):
    print(f"\nO baralho contém {len(baralho)} cartas:")
    for carta in baralho:
        print(f"{carta[0]}{carta[1]}", end=' ')
    print()

def dar_as_cartas(baralho, jogadores, num_cartas_por_jogador):
    total_necessario = len(jogadores) * num_cartas_por_jogador
    if total_necessario > len(baralho):
        print(f"\nNão há cartas suficientes: são necessárias {total_necessario}, "
              f"mas o baralho tem apenas {len(baralho)}.")
        return False
    for jogador in jogadores:
        jogador['mao'] = [baralho.pop() for _ in range(num_cartas_por_jogador)]
    return True

def mostrar_jogadores(jogadores):
    for jogador in jogadores:
        print(f"\n{jogador['nome']} tem {len(jogador['mao'])} cartas:")
        for carta in jogador['mao']:
            print(f"{carta[0]}{carta[1]}", end=' ')
        print()

def ler_inteiro(msg):
    while True:
        try:
            valor = int(input(msg))
            if valor > 0:
                return valor
            print("Digite um número maior que zero.")
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")

def ler_sim_nao(msg):
    while True:
        resposta = input(msg).strip().lower()
        if resposta in ('s', 'n'):
            return resposta == 's'
        print("Resposta inválida. Digite 's' ou 'n'.")


print("Bem-vindo ao jogo de cartas!")
num_jogadores = ler_inteiro("Digite o número de jogadores: ")
print("Informe o nome dos jogadores:")
jogadores = []
for i in range(num_jogadores):
    nome = input(f"Jogador {i + 1}: ").strip() or f"Jogador {i + 1}"
    jogadores.append({'nome': nome, 'mao': []})
num_baralhos = ler_inteiro("Informe a quantidade de baralhos a serem usados: ")
incluir_coringas = ler_sim_nao("Deseja incluir coringas? (s/n): ")
num_cartas_por_jogador = ler_inteiro("Informe a quantidade de cartas a serem distribuídas para cada jogador: ")

baralho = gerar_baralho(num_baralhos, incluir_coringas)
mostrar_baralho(baralho)
if dar_as_cartas(baralho, jogadores, num_cartas_por_jogador):
    mostrar_baralho(baralho)
    mostrar_jogadores(jogadores)
