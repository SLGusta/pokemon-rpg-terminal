import pickle
from time import sleep
from pokemon import *
from pessoas import *

def escolher_pokemon_inicial(Player):
    print("Olá {}, você poderá escolher agora o Pokemon que irá lhe acompanhar nessa jornada".format(player))

    Charmander = PokemonFogo("Charmander", level=5)
    Bulbasaur = PokemonPlanta("Bulbasaur", level=5)
    Squirtle = PokemonAgua("Squirtle", level=5)

    print("Você possui 3 escolhas: ")
    print("1-", Charmander)
    print("2-", Bulbasaur)
    print("3-", Squirtle)

    while True:
        escolha = input("Escolhar o seu Pokemon: ")

        if escolha == "1":
            player.capturar(Charmander)
            break
        elif escolha == "2":
            player.capturar(Bulbasaur)
            break
        elif escolha == "3":
            player.capturar(Squirtle)
            break
        else:
            print("Escolha Inválida")

def salvar_jogo(player):
    try:
        with open("database.db", "wb") as arquivo:
            pickle.dump(player, arquivo)
            print("Jogo salvo com sucesso!")
    except Exception as error:
        print("Erro ao salvar o jogo")
        print(error)

def carregar_jogo():
    try:
        with open("database.db", "rb") as arquivo:
            player = pickle.load(arquivo)
            return player
    except Exception as error:
        print("Save não encontrado")

if __name__ == "__main__":
    print("---------------------------------------------")
    print("Bem vindo ao game Pokemon RPG de Terminal")
    print("---------------------------------------------")
    sleep(1)

    player = carregar_jogo()

    if not player:
        nome = input("Qual o seu nome: ")
        player = Player(nome)
        print(f"Olá {nome}, esse é um mundo habitado por pokemons, a partir de agora sua missão é se tornar um mestre pokemon!")
        sleep(1)
        print("Capture o máximo de pokemon que conseguir e lute com seus inimigos")
        sleep(0.5)
        player.mostrar_dinheiro()

        if player.pokemons:
            print("Já vi que você tem alguns pokemons")
            player.mostrar_pokemons()
        else:
            print("Você não tem nenhum pokemon, portanto precisa escolher um")
            escolher_pokemon_inicial(player)
        
        print("Pronto, agora que você já possui um pokemon, enfrente  seu Rival Gary")
        gary = Inimigo(nome="Gary", pokemons=[PokemonAgua("Squirtle", level=5)])
        player.batalhar(gary)
        salvar_jogo(player)

    while True:
        print("---------------------------------------------")
        print("O que deseja fazer?")
        print("1 - Explorar pelo mundão a fora")
        print("2 - Lutar com um inimigo")
        print("3 - Ver PoKeagenda")
        print("0 - Sair do Jogo")

        escolha = input("Sua escolha: ")

        match  escolha:
            case "0":
                print("Fechando o jogo...")
                sleep(2)
                break

            case "1":
                print("Saindo para explorar...")
                sleep(1)
                player.explorar()
                salvar_jogo(player)
                sleep(1)
                
            case "2":
                print("Procurando um inimigo...")
                sleep(2)

                inimigo_aleatorio = Inimigo()

                player.batalhar(inimigo_aleatorio)
                salvar_jogo(player)
                sleep(1)
            
            case "3":
                print("PoKeagenda...")
                sleep(1)
                player.mostrar_pokemons()
                sleep(1)
                
            case _:
                print("Escolha inválida")
                sleep(1)