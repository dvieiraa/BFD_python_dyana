class Planeta:
    def __init__(self, nome, raio_equatorial, distancia_do_sol, composicao):
        self.nome = nome
        self.raio_equatorial = raio_equatorial
        self.distancia_do_sol = distancia_do_sol  # em milhões de km
        self.composicao = composicao

    def apresentar(self):
        print("Planeta:", self.nome)
        print("Raio Equatorial (km):", self.raio_equatorial)
        print("Distância do Sol (milhões de km):", self.distancia_do_sol)
        print("Composição:", self.composicao)
        print()


def distancia_em_ua(distancia_milhoes_km):
    # 1 UA = 150 milhões de km
    return distancia_milhoes_km / 150


# Criando 3 planetas
terra = Planeta("Terra", 6371, 150, "Rochoso")
jupiter = Planeta("Júpiter", 69911, 778, "Gasoso")
marte = Planeta("Marte", 3390, 228, "Rochoso")

# Apresentação dos planetas
terra.apresentar()
print(f"Distância em UA: {distancia_em_ua(terra.distancia_do_sol):.2f}")
print()

jupiter.apresentar()
print(f"Distância em UA: {distancia_em_ua(jupiter.distancia_do_sol):.2f}")
print()

marte.apresentar()
print(f"Distância em UA: {distancia_em_ua(marte.distancia_do_sol):.2f}")