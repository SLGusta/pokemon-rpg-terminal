import random
from pokemon import *


NOMES = ["Ana",
    "Bruno",
    "Carlos",
    "Daniela",
    "Eduardo",
    "Fernanda",
    "Gabriel",
    "Helena",
    "Igor",
    "Juliana",
    "Kaique",
    "Larissa",
    "Marcelo",
    "Natália",
    "Otávio",
    "Patrícia",
    "Quésia",
    "Rafael",
    "Sabrina",
    "Thiago",
    "Úrsula",
    "Vinícius",
    "Wellington",
    "Xênia",
    "Yasmin",
    "Zeca",
    "Amanda",
    "Bianca",
    "Caio",
    "Diego"]

POKEMONS = [
    PokemonPlanta("Bulbasaur"),
    PokemonPlanta("Ivysaur"),
    PokemonPlanta("Venusaur"),

    PokemonFogo("Charmander"),
    PokemonFogo("Charmeleon"),
    PokemonFogo("Charizard"),
    PokemonFogo("Vulpix"),
    PokemonFogo("Ninetales"),
    PokemonFogo("Growlithe"),
    PokemonFogo("Arcanine"),
    PokemonFogo("Ponyta"),
    PokemonFogo("Rapidash"),
    PokemonFogo("Magmar"),
    PokemonFogo("Flareon"),
    PokemonFogo("Moltres"),

    PokemonAgua("Squirtle"),
    PokemonAgua("Wartortle"),
    PokemonAgua("Blastoise"),
    PokemonAgua("Psyduck"),
    PokemonAgua("Golduck"),
    PokemonAgua("Poliwag"),
    PokemonAgua("Poliwhirl"),
    PokemonAgua("Poliwrath"),
    PokemonAgua("Tentacool"),
    PokemonAgua("Tentacruel"),
    PokemonAgua("Seel"),
    PokemonAgua("Dewgong"),
    PokemonAgua("Shellder"),
    PokemonAgua("Cloyster"),
    PokemonAgua("Krabby"),
    PokemonAgua("Kingler"),
    PokemonAgua("Horsea"),
    PokemonAgua("Seadra"),
    PokemonAgua("Goldeen"),
    PokemonAgua("Seaking"),
    PokemonAgua("Staryu"),
    PokemonAgua("Starmie"),
    PokemonAgua("Magikarp"),
    PokemonAgua("Gyarados"),
    PokemonAgua("Lapras"),
    PokemonAgua("Vaporeon"),

    PokemonEletrico("Pikachu"),
    PokemonEletrico("Raichu"),
    PokemonEletrico("Magnemite"),
    PokemonEletrico("Magneton"),
    PokemonEletrico("Voltorb"),
    PokemonEletrico("Electrode"),
    PokemonEletrico("Electabuzz"),
    PokemonEletrico("Jolteon"),
    PokemonEletrico("Zapdos"),

    PokemonPedra("Geodude"),
    PokemonPedra("Graveler"),
    PokemonPedra("Golem"),
    PokemonPedra("Onix"),
    PokemonPedra("Rhyhorn"),
    PokemonPedra("Rhydon"),
    PokemonPedra("Omanyte"),
    PokemonPedra("Omastar"),
    PokemonPedra("Kabuto"),
    PokemonPedra("Kabutops"),

    PokemonFantasma("Gastly"),
    PokemonFantasma("Haunter"),
    PokemonFantasma("Gengar"),

    PokemonPsiquico("Abra"),
    PokemonPsiquico("Kadabra"),
    PokemonPsiquico("Alakazam"),
    PokemonPsiquico("Drowzee"),
    PokemonPsiquico("Hypno"),
    PokemonPsiquico("MrMime"),
    PokemonPsiquico("Jynx"),
    PokemonPsiquico("Mewtwo"),
    PokemonPsiquico("Mew"),

    PokemonLutador("Machop"),
    PokemonLutador("Machoke"),
    PokemonLutador("Machamp"),
    PokemonLutador("Hitmonlee"),
    PokemonLutador("Hitmonchan"),

    PokemonVenenoso("Ekans"),
    PokemonVenenoso("Arbok"),
    PokemonVenenoso("Nidoran♀"),
    PokemonVenenoso("Nidorina"),
    PokemonVenenoso("Nidoqueen"),
    PokemonVenenoso("Nidoran♂"),
    PokemonVenenoso("Nidorino"),
    PokemonVenenoso("Nidoking"),
    PokemonVenenoso("Zubat"),
    PokemonVenenoso("Golbat"),
    PokemonVenenoso("Grimer"),
    PokemonVenenoso("Muk"),
    PokemonVenenoso("Koffing"),
    PokemonVenenoso("Weezing"),

    PokemonInseto("Caterpie"),
    PokemonInseto("Metapod"),
    PokemonInseto("Butterfree"),
    PokemonInseto("Weedle"),
    PokemonInseto("Kakuna"),
    PokemonInseto("Beedrill"),
    PokemonInseto("Paras"),
    PokemonInseto("Parasect"),
    PokemonInseto("Venonat"),
    PokemonInseto("Venomoth"),
    PokemonInseto("Scyther"),
    PokemonInseto("Pinsir"),

    PokemonNormal("Pidgey"),
    PokemonNormal("Pidgeotto"),
    PokemonNormal("Pidgeot"),
    PokemonNormal("Rattata"),
    PokemonNormal("Raticate"),
    PokemonNormal("Spearow"),
    PokemonNormal("Fearow"),
    PokemonNormal("Jigglypuff"),
    PokemonNormal("Wigglytuff"),
    PokemonNormal("Meowth"),
    PokemonNormal("Persian"),
    PokemonNormal("Farfetch'd"),
    PokemonNormal("Doduo"),
    PokemonNormal("Dodrio"),
    PokemonNormal("Lickitung"),
    PokemonNormal("Chansey"),
    PokemonNormal("Kangaskhan"),
    PokemonNormal("Tauros"),
    PokemonNormal("Ditto"),
    PokemonNormal("Eevee"),
    PokemonNormal("Porygon"),
    PokemonNormal("Snorlax"),

    PokemonDragao("Dratini"),
    PokemonDragao("Dragonair"),
    PokemonDragao("Dragonite"),
]

class Pessoa:

    def __init__(self, nome=None, pokemons=[], dinheiro=100):
        if nome:
            self.nome = nome
        else:
            self.nome = random.choice(NOMES)

        self.pokemons = pokemons

        self.dinheiro = dinheiro

    def __str__(self):
        return self.nome
    
    def mostrar_pokemons(self):
        if self.pokemons:
            print("Pokemons de {}:".format(self))
            for index, pokemon in enumerate(self.pokemons):
                print("{} - {}".format(index, pokemon))
        else:
            print("{} não tem nenhum pokemon". format(self))

    def escolher_pokemon(self):
        if self.pokemons:
            pokemon_escolhido = random.choice(self.pokemons)
            print("{} eu escolho você {}".format(self, pokemon_escolhido))
            return pokemon_escolhido
        else:
            print("ERRO: Esse jogador não tem nenhum pokemon para ser escolhido!.")
        
    def mostrar_dinheiro(self):
        print(f"Você possui R${self.dinheiro}")

    def ganhar_dinheiro(self, quantidade):
        self.dinheiro += quantidade
        print(f"Você ganhou R${quantidade}")
        self.mostrar_dinheiro()
    
    def batalhar(self, pessoa):
        print("{} iniciou uma batalha com {}".format(self, pessoa))

        pessoa.mostrar_pokemons()
        pokemon_inimigo = pessoa.escolher_pokemon()

        pokemon = self.escolher_pokemon()

        if pokemon and pokemon_inimigo:
            while True:
                vitoria = pokemon.atacar(pokemon_inimigo)
                if vitoria:
                    print(f"{self} Ganhou a batalha")
                    self.ganhar_dinheiro(pokemon_inimigo.level * 100)
                    break

                vitoria_inimiga = pokemon_inimigo.atacar(pokemon)
                if vitoria_inimiga:
                    print(f"{pessoa} Ganhou a batalha")
                    break
        else:
            print("Essa batalha não pode ocorrer")




class Player(Pessoa):
    tipo = "player"

    def capturar(self, pokemon):
        self.pokemons.append(pokemon)
        print("{} capturou {}!".format(self, pokemon))

    def escolher_pokemon(self):
        self.mostrar_pokemons()

        if self.pokemons:
            while True:
                escolha = input("Escolhar o seu Pokemon: ")
                try:
                    escolha = int(escolha)
                    pokemon_escolhido = self.pokemons[escolha]
                    print("{} eu escolho você!!!".format(pokemon_escolhido))
                    return pokemon_escolhido
                except:
                    print("Escolha Inválida")
        else:
            print("ERRO: Esse jogador não tem nenhum pokemon para ser escolhido!.")

    def explorar(self):
        if random.random () <= 0.3:
            pokemon = random.choice(POKEMONS)
            print(f"Um pokemon selvagem apareceu: {pokemon}")
            
            escolha = input("Deseja capturar um pokemon? (s/n)")
            if escolha == 's':
                if random.random() >= 0.5:
                    self.capturar(pokemon)
                else:
                    print(f"{pokemon} Fugiu!!!")
            else:
                print("Boa viagem")
        else:
            print("Essa exploração não deu em nada")


class Inimigo(Pessoa):
    tipo = "inimigo"

    def __init__(self, nome=None, pokemons=None):
        if not pokemons:
            pokemons_aleatorios = []
            for i in range(random.randint(1, 6)):
                pokemons_aleatorios.append(random.choice(POKEMONS))

            super().__init__(nome=nome, pokemons=pokemons_aleatorios)
        else:
            super().__init__(nome=nome, pokemons=pokemons)