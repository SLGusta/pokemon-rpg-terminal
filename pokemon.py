import random


class Pokemon:

    def __init__(self, especie, level=None, nome=None): #Método construtor
        self.especie = especie

        if level:
            self.level = level
        else:
            self.level = random.randint(1, 100)

        if nome:
            self.nome = nome
        else:
            self.nome = especie
    
        self.ataque = self.level * 5
        self.vida = self.level * 10

    def __str__(self):
        return "{}({})".format(self.nome, self.level)
    
    def atacar(self, pokemon):
        ataque_efetivo = int((self.ataque * random.random() * 1.3))
        pokemon.vida = pokemon.vida - ataque_efetivo
        
        print(f"{pokemon} perdeu {ataque_efetivo} pontos de vida")

        if pokemon.vida <= 0:
            print(f"{pokemon} foi Derrotado")
            return True
        else:
            return False


class PokemonEletrico(Pokemon):
    tipo = "eletrico"

    def atacar(self, pokemon):
        print("{} lançou Raio do Trovão em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonFogo(Pokemon):
    tipo = "fogo"

    def atacar(self, pokemon):
        print("{} lançou Bola de Fogo em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonAgua(Pokemon):
    tipo = "água"

    def atacar(self, pokemon):
        print("{} lançou Surf em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonPlanta(Pokemon):
    tipo = "planta"

    def atacar(self, pokemon):
        print("{} lançou Chicote de Vinha em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonPedra(Pokemon):
    tipo = "pedra"

    def atacar(self, pokemon):
        print("{} lançou Deslizamento de Rochas em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonFantasma(Pokemon):
    tipo = "fantasma"

    def atacar(self, pokemon):
        print("{} lançou Bola Sombria em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonPsiquico(Pokemon):
    tipo = "psiquico"

    def atacar(self, pokemon):
        print("{} lançou Psíquico em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonDragao(Pokemon):
    tipo = "dragao"

    def atacar(self, pokemon):
        print("{} lançou Garra de Dragão em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonLutador(Pokemon):
    tipo = "lutador"

    def atacar(self, pokemon):
        print("{} lançou Soco Dinâmico em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonVenenoso(Pokemon):
    tipo = "venenoso"

    def atacar(self, pokemon):
        print("{} lançou Bomba de Lodo em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonInseto(Pokemon):
    tipo = "inseto"

    def atacar(self, pokemon):
        print("{} lançou Tesoura X em {}".format(self, pokemon))
        return super().atacar(pokemon)


class PokemonNormal(Pokemon):
    tipo = "normal"

    def atacar(self, pokemon):
        print("{} lançou Investida em {}".format(self, pokemon))
        return super().atacar(pokemon)