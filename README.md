# 🌳 Zorblin Salva a Floresta

Bem-vindo(a) ao jogo **Zorblin Salva a Floresta**!  
Ajude o herói Zorblin a proteger os jardins enquanto evita perigosos inimigos pelo caminho.

---

## 🎮 Sobre o jogo

- Gênero: **Platformer 2D**
- Feito com: [Python](https://www.python.org/) + [PGZero](https://pygame-zero.readthedocs.io/en/stable/)
- Recursos:
  - Movimento com animação
  - Pulo e colisão com plataformas
  - Inimigos animados com movimento contínuo
  - Game Over com opção de reinício
  - Música de fundo e efeitos sonoros
  - Tela de menu

---

## 📂 Estrutura do Projeto

```
ZorblinGame/
├── jogo.py
├── images/
│   ├── background.png
│   ├── hero_idle.png
│   ├── hero_walk_a.png
│   ├── hero_walk_b.png
│   ├── enemy_1_a.png
│   ├── enemy_1_b.png
│   ├── enemy_2_walk_a.png
│   └── enemy_2_walk_b.png
├── sounds/
│   ├── hit.wav
│   └── jump.wav
├── music/
|   ├── bgm.mp3
└── README.md
```
---

## Como Rodar no Windows

### Pré-requisitos:

1. **Instale o Python 3.11 ou superior**  
   [https://www.python.org/downloads/windows/](https://www.python.org/downloads/windows/)

2. **Instale o PIP** (se ainda não tiver)

3. **Instale as dependências no terminal (Prompt de Comando):**

```bash
pip install pgzero pygame
```

---

### Para rodar o jogo:

Navegue até a pasta onde está o arquivo `jogo.py`, e digite:

```bash
python jogo.py
```

⚠️ **Importante**: certifique-se de que está na mesma pasta onde estão as subpastas `images/` e `sounds/`.

---

## ⌨️ Controles

| Tecla / Ação       | Função                             |
|--------------------|------------------------------------|
| `←` ou `→`         | Mover o personagem                 |
| `↑`                | Pular                              |
| `S`                | Ativar/desativar música            |
| `ESC`              | Sair do jogo                       |
| `Mouse (clique)`   | Iniciar o jogo na tela de menu     |
| `R`                | Reiniciar após o Game Over         |

---


## 📝 Créditos

Criado com ❤️ por [Andréia Maria Possali da Silva]  
Sprites e sons utilizados com fins educacionais.