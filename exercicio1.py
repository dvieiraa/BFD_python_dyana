class Cliente:
    def __init__(self, nome, cpf, endereco):
        self.nome = nome
        self.cpf = cpf
        self.endereco = endereco

    def mostrar_dados(self):
        print("Nome:", self.nome)
        print("CPF:", self.cpf)
        print("Endereço:", self.endereco)

    def alterar_dados(self, nome=None, endereco=None):
        if nome:
            self.nome = nome
        if endereco:
            self.endereco = endereco
        print("Dados atualizados com sucesso!")


class Conta_Corrente(Cliente):
    def __init__(self, nome, cpf, endereco, saldo=0):
        super().__init__(nome, cpf, endereco)
        self.__saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso!")
        else:
            print("Valor inválido para depósito.")

    def sacar(self, valor):
        if valor <= 0:
            print("Valor inválido para saque.")
        elif valor > self.__saldo:
            print("Saldo insuficiente!")
        else:
            self.__saldo -= valor
            print(f"Saque de R${valor:.2f} realizado com sucesso!")

    def consultar_saldo(self):
        print(f"Saldo atual: R${self.__saldo:.2f}")

    def ver_informacoes(self):
        self.mostrar_dados()
        self.consultar_saldo()


# Teste
cliente1 = Conta_Corrente("Dyana Vieira", "174.947.237-66", "Niterói - RJ")

cliente1.ver_informacoes()
print()

# Alterados: valores diferentes e sequência mais realista
cliente1.depositar(1200)
cliente1.consultar_saldo()
cliente1.sacar(350)
cliente1.consultar_saldo()
cliente1.depositar(800)
cliente1.consultar_saldo()
print()

cliente1.alterar_dados(nome="Dyana Vieira", endereco="Rio de Janeiro - RJ")
cliente1.ver_informacoes()


