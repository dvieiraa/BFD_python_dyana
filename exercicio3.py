class Carro:
    def __init__(self, modelo, marca, ano, potencia, cambio, preco):
        self.modelo = modelo
        self.marca = marca
        self.ano = ano
        self.potencia = potencia
        self.cambio = cambio
        self.preco = preco

    def mostrar_modelo(self):
        return f"Modelo: {self.modelo}"

    def mostrar_marca(self):
        return f"Marca: {self.marca}"

    def mostrar_ano(self):
        return f"Ano de lançamento: {self.ano}"

    def mostrar_potencia(self):
        return f"Potência: {self.potencia}"

    def mostrar_cambio(self):
        return f"Câmbio: {self.cambio}"

    def mostrar_preco(self):
        return f"Preço de lançamento: R${self.preco:.2f}"


# Criando 3 carros
carro1 = Carro("Civic", "Honda", 2020, "2.0", "Automático", 115000)
carro2 = Carro("Onix", "Chevrolet", 2022, "1.0", "Manual", 78000)
carro3 = Carro("Corolla", "Toyota", 2021, "1.8", "Automático", 120000)

# Testando os métodos
#carro 1

print(carro1.mostrar_modelo())
print(carro1.mostrar_marca())
print(carro1.mostrar_ano())
print(carro1.mostrar_potencia())
print(carro1.mostrar_cambio())
print(carro1.mostrar_preco())

#carro 2

print(carro2.mostrar_modelo())
print(carro2.mostrar_marca())
print(carro2.mostrar_ano())
print(carro2.mostrar_potencia())
print(carro2.mostrar_cambio())
print(carro2.mostrar_preco())

#carro 3

print(carro3.mostrar_modelo())
print(carro3.mostrar_marca())
print(carro3.mostrar_ano())
print(carro3.mostrar_potencia())
print(carro3.mostrar_cambio())
print(carro3.mostrar_preco())