
clientes_fidelizacao = {}

def Menu():
    print('\nCoffee Shops Tia Rosa')
    print('1- Faça seu Pedido:')
    print('2- Olhar Promoções:')
    print('3- Ver preços:')
    print('4- Acompanhar minha fidelização:')

def opcao_1():
    meu_pedido = []
    cardapio = ('cappuccino', 'bolo', 'biscoito', 'pão', 'torta', 'pudim', 'donuts', 'expresso', 'leite')
    
    nome = input('Qual seu nome? ')
    
    while True:
        pedido = input('Escolha um de nossos pedidos: ')
        if pedido in cardapio:
            meu_pedido.append(pedido)
            print(f'Seu pedido atual é: {meu_pedido}')
            

            res = input('Quer algo mais? S/N ').lower()

            if res != 's':
                print(f'Seu pedido é: {meu_pedido}')
                
    
                if nome in clientes_fidelizacao:
                    clientes_fidelizacao[nome] += 1
                else:
                    clientes_fidelizacao[nome] = 1
                
                break
        else:
            print('Não temos isso no cardápio')

def opcao_2():
    Promocoes = {'cappuccino': '10', 'bolo': '6', 'biscoito': '2', 'pudim': '4'}
    print('----Promoções do dia----')
    for item, preco in Promocoes.items():
        print(f'{item} no valor de R${preco}')

def opcao_3():
    precos = {'cappuccino': '10', 'bolo': '6', 'biscoito': '2', 'pudim': '4', 'pão': '2', 'torta': '5', 'donuts': '3', 'expresso': '4', 'leite': '2'}
    for produto, preco in precos.items():
        print(f'{produto}, R${preco}')

def opcao_4():
    cliente = input('Qual seu nome? ')
    if cliente in clientes_fidelizacao:
        pedidos_feitos = clientes_fidelizacao[cliente]
        
        if pedidos_feitos >= 2:
            print(f'Parabéns, {cliente}! Você fez {pedidos_feitos} pedidos e ganhou um café grátis! Vá ao caixa para pegar.')
            clientes_fidelizacao[cliente] = 0
            print('Sua contagem de pedidos foi reiniciada.')
        else:
            faltam = 2 - pedidos_feitos
            print(f'Olá, {cliente}! Você já fez {pedidos_feitos} pedidos. Faltam {faltam} para ganhar um café grátis!')
    else:
        print('Você ainda não tem pedidos no nosso sistema de fidelização. Faça um pedido para começar')

while True:
    Menu()
    try:
        opcao = int(input('Escolha uma opção:'))
        if opcao == 1:
            opcao_1()
        elif opcao == 2:
            opcao_2()
        elif opcao == 3:
            opcao_3()
        elif opcao == 4:
            opcao_4()
        else:
            print('Opção inválida, escolha uma das opções do menu.')
    except ValueError:
        print('Inválido, digite um certo.')