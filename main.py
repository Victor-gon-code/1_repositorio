class painel_dono:
    def __init__(self):
        self.estoque_interno = Estoque()
        self.cadastro_interno = Cadastro()
    
    def iniciar_painel(self):
        while True:
            print('olá chefe, seja bem vindo')
            print('o que gostaria de ver?')
            print('digite 1 para ver seu estoque')
            print('digite 2 para acessar seus clientes')
            print('digite 3 para fechar o painel')
            comando = input('=> ')
            if comando == '1':
                self.estoque_interno.mostrar_roupas()
                self.estoque_interno.mostrar_quantidade()
            if comando == '2':
                self.cadastro_interno.mostrar_cadastros()
            if comando == '3':
                print('fechando painel, até logo!!!')
                break


class Estoque:
    def __init__(self):
        self.estoque = []

    def adicionar_roupa(self, *estoque):
        for roupa in estoque:
            self.estoque.append(roupa)
        # print ('roupa adicionada')

    def mostrar_roupas(self):
        for roupa in self.estoque:
            print (roupa.tipo)
            print (roupa.quantidade)

    def mostrar_quantidade(self):
        for roupa in self.estoque:
            if roupa.quantidade > 1:
                print(f'temos {roupa.quantidade} unidade(s) de {roupa.tipo}')

class Roupas():
    def __init__(self, tipo, quantidade):
        self.tipo = tipo
        self.quantidade = quantidade

class Cliente:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

class Cadastro:
    def __init__(self):
        self.dados_cliente = []

    def novo_cliente(self, *dados):
        for cliente in dados:
            self.dados_cliente.append(cliente)

    def mostrar_cadastros(self):
            for cliente in self.dados_cliente:
                print (cliente.nome)
                print (cliente.cpf)



R1 = Roupas('camiseta', 3)
R2 = Roupas('camisa', 5)
c1 = Cliente('joao', '8888888888888')
painel_dono = painel_dono()
painel_dono.estoque_interno.adicionar_roupa(R1, R2)
painel_dono.cadastro_interno.novo_cliente(c1)
painel_dono.iniciar_painel()
            
        
