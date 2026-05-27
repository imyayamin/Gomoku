import random
import time

def criar_tabuleiro(tamanho = 19):
    return[['.' for _ in range(tamanho)] for _ in range(tamanho)]

def imprimir_tabuleiro(tabuleiro):
    tamanho = len(tabuleiro)
    
    print('  ', end='')
    for j in range(tamanho):
        print(f'{j:4}', end='')
    print()
    
    for i in range(tamanho):
        print(f'{i:4} ', end='')
        
        for valor in tabuleiro[i]:
            print(f'{valor:4}', end='')
            
        print()
    
def preencher(escolha):
    if escolha == 'sim':
        tabuleiro[1][1]='cu'

escolha = input("preencher? sim nao")
    
tabuleiro = criar_tabuleiro(19)
imprimir_tabuleiro(tabuleiro)


