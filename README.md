# 🎮 Pokémon RPG Terminal

Um RPG inspirado no universo Pokémon desenvolvido em Python para execução diretamente no terminal.

O jogador inicia sua jornada escolhendo um Pokémon inicial e, a partir daí, pode explorar o mundo, capturar criaturas selvagens, enfrentar treinadores inimigos e evoluir sua equipe rumo ao título de Mestre Pokémon.

---

## 📖 Sobre o Projeto

Este projeto foi desenvolvido utilizando Programação Orientada a Objetos (POO) em Python, simulando mecânicas clássicas dos jogos Pokémon de forma simples e didática.

Durante a aventura o jogador pode:

- Escolher um Pokémon inicial.
- Explorar o mapa em busca de Pokémon selvagens.
- Capturar novos Pokémon.
- Enfrentar inimigos aleatórios.
- Ganhar dinheiro ao vencer batalhas.
- Salvar e carregar seu progresso automaticamente.

---

## 🚀 Funcionalidades

### Sistema de Treinador

- Criação de personagem.
- Gerenciamento de equipe Pokémon.
- Sistema de dinheiro.
- Captura de novos Pokémon.

### Sistema de Batalha

- Escolha manual do Pokémon.
- Inimigos controlados pela IA.
- Ataques específicos para cada tipo.
- Cálculo de dano baseado em nível.

### Sistema de Exploração

- Encontrar Pokémon selvagens aleatoriamente.
- Possibilidade de captura.
- Eventos gerados por probabilidade.

### Sistema de Salvamento

- Salvamento automático utilizando Pickle.
- Continuação da jornada após fechar o jogo.

---

## 🏗️ Estrutura do Projeto

```text
pokemon-rpg-terminal/
│
├── main.py
├── pokemon.py
├── pessoas.py
├── database.db
├── .gitignore
└── README.md
```

### Arquivos

| Arquivo | Descrição |
|----------|------------|
| `main.py` | Fluxo principal do jogo |
| `pokemon.py` | Classes dos Pokémon e sistema de combate |
| `pessoas.py` | Classes Player, Inimigo e mecânicas de exploração |
| `database.db` | Arquivo de salvamento do jogador |

---

## 🧠 Conceitos Utilizados

- Programação Orientada a Objetos (POO)
- Herança
- Polimorfismo
- Encapsulamento
- Manipulação de Arquivos
- Serialização com Pickle
- Geração de eventos aleatórios
- Estruturas de repetição e decisão

---

## ⚙️ Tecnologias

- Python 3.x
- Biblioteca padrão do Python

Dependências externas não são necessárias.

---

## 📥 Instalação

Clone o repositório:

```bash
git clone https://github.com/seuusuario/pokemon-rpg-terminal.git
```

Entre na pasta do projeto:

```bash
cd pokemon-rpg-terminal
```

Execute o jogo:

```bash
python main.py
```

ou

```bash
python3 main.py
```

---

## 🎮 Como Jogar

Ao iniciar o jogo:

1. Informe o nome do treinador.
2. Escolha um Pokémon inicial:
   - Charmander 🔥
   - Bulbasaur 🌱
   - Squirtle 💧

Após isso você poderá:

| Opção | Ação |
|---------|---------|
| 1 | Explorar o mundo |
| 2 | Lutar contra um inimigo |
| 3 | Ver seus Pokémon |
| 0 | Sair do jogo |

---

## 📸 Exemplo de Execução

```text
---------------------------------------------
Bem vindo ao game Pokemon RPG de Terminal
---------------------------------------------

Qual o seu nome: Ash

Olá Ash, esse é um mundo habitado por pokemons

Você não tem nenhum pokemon, portanto precisa escolher um

1 - Charmander(5)
2 - Bulbasaur(5)
3 - Squirtle(5)

Escolha o seu Pokemon:
```

---

## 🔮 Melhorias Futuras

- [ ] Sistema de experiência (XP)
- [ ] Evolução de Pokémon
- [ ] Sistema de tipos com vantagens e desvantagens
- [ ] Loja Pokémon
- [ ] Itens de cura
- [ ] Pokébolas com diferentes taxas de captura
- [ ] Sistema de ginásios
- [ ] Elite Four
- [ ] Ranking de treinadores
- [ ] Interface gráfica com Tkinter ou Pygame

---

## 🐛 Problemas Conhecidos

- O sistema ainda não possui evolução de Pokémon.
- Não há vantagem elemental entre tipos.
- O arquivo de salvamento utiliza Pickle e não possui criptografia.

---

## 🤝 Contribuições

Contribuições são bem-vindas.

Caso encontre bugs ou tenha sugestões de melhorias, abra uma Issue ou envie um Pull Request.

---

## 📄 Licença

Este projeto está licenciado sob a licença MIT.

---

## 👨‍💻 Autor

Desenvolvido por **Gusthavo**.

Projeto criado para estudos de Python, Programação Orientada a Objetos e desenvolvimento de jogos em terminal.
