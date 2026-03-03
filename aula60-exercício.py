#lista de compras
lista_de_compras = []

while True:
    print('\nLista de compras:')
    if lista_de_compras:
        for i, item in enumerate(lista_de_compras):
            print(i, '-', item)
    else:
        print('Lista vazia.')

    print('\nOpções:')
    print('[a] Adicionar item')
    print('[d] Deletar item')
    print('[s] Sair')

    opcao = input('Escolha uma opção: ').lower()

    if opcao == 'a':
        item = input('Digite o item a adicionar: ')
        lista_de_compras.append(item)

    elif opcao == 'd':
        if lista_de_compras:
            indice = int(input('Digite o índice do item a deletar: '))
            del lista_de_compras[indice]
        else:
            print('Não há itens para deletar.')

    elif opcao == 's':
        print('Saindo...')
        break

    else:
        print('Opção inválida.')


    