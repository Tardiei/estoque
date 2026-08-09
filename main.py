import funcoes
import json
from colorama import Fore, init
init(autoreset=True)

estoque = funcoes.carregar_estoque()

print(f'{Fore.CYAN}1--->Pesquisar Peça\n2--->Adicionar peça\n3--->Remover peça\n4--->Adicionar completo\n5--->Sair')

while True:
    opcao = int(input('Digite a opção desejada: '))
    
    if opcao == 1:
        carro = input("digite o nome do carro: ")
        if carro in estoque:
            pesquisa = input(f'digite o nome da peça para {carro}: ')
            if pesquisa == "":
                for peca, quantidade in estoque[carro].items():
                    print(f'{Fore.BLUE}peça: {peca}, quantidade: {quantidade}')
            elif pesquisa in estoque[carro]:
                print(f'{Fore.BLUE}a peça {pesquisa} está no estoque do {carro} com {estoque[carro][pesquisa]} unidades.')
            else:
                print(f'{Fore.RED}nao temos essa peça no estoque de {carro}')
        else:
            print(f'Carro {carro} não encontrado no estoque.')
    
    elif opcao == 2:
        carro = input('digite o nome do carro: ')
        if carro not in estoque:
            print(f'Carro {carro} não encontrado. Criando novo...')
            estoque[carro] = {}       
        peca = input(f'digite a peça que deseja adicionar para {carro}: ')
        quantidade = int(input(f'quantas {peca}? '))
        if peca in estoque[carro]:
            estoque[carro][peca] += quantidade
        else:
            estoque[carro][peca] = quantidade
        funcoes.salvar_estoque(estoque)
        print(f'{quantidade} de {peca} adicionado ao {carro}.')

    elif opcao == 3:
        carro = input('digite o nome do carro: ')
        if carro in estoque:
            peça = input(f'digite a peça que deseja remover do {carro}: ')
            if peça in estoque[carro]:
                quantidade = int(input(f'quantas {peça} deseja remover? '))
                if quantidade == 0:
                    print(f'{Fore.RED}quantidade invalida, nao é possivel remover 0 peças.')
                elif quantidade <= estoque[carro][peça]:
                    estoque[carro][peça] -= quantidade
                    if estoque[carro][peça] == 0:
                        del estoque[carro][peça]
                        funcoes.salvar_estoque(estoque)
                        print(f'{Fore.LIGHTBLUE_EX}{peça} removida do estoque de {carro}.')
    elif opcao == 4:
        carro = input('digite o nome do carro: ')
        if carro not in estoque:
            print(f'{carro} nao encontrado. criando novo e adicionando peças...')
            estoque[carro] = {'parachoque dianteiro': 1, 'parachoque traseiro': 1, 'farol L.D': 1, 'farol L.E': 1, 'lanterna L.D': 1, 'lanterna L.E': 1, 'capo': 1, 'porta D.D': 1, 'porta D.E': 1, 'porta T.E': 1, 'porta T.D': 1, 'paralama L.D': 1, 'paralama L.E': 1, 'retrovisor L.D': 1, 'retrovisor L.E': 1,}
            funcoes.salvar_estoque(estoque)
            print(f'{Fore.GREEN}estoque do {carro} criado com sucesso!')
        elif carro in estoque:
            print(f'{carro} ja existe no estoque. adicionando peças...')
            estoque[carro].update({'parachoque dianteiro': 1, 'parachoque traseiro': 1, 'farol L.D': 1, 'farol L.E': 1, 'lanterna L.D': 1, 'lanterna L.E': 1, 'capo': 1, 'porta D.D': 1, 'porta D.E': 1, 'porta T.E': 1, 'porta T.D': 1, 'paralama L.D': 1, 'paralama L.E': 1, 'retrovisor L.D': 1, 'retrovisor L.E': 1})
            funcoes.salvar_estoque(estoque)
    elif opcao == 5:
        print(f'{Fore.RED} obrigado por usar o estoque V1 do Tardiei')
        break