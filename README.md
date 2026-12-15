# 🎰 Python Lucky Spin

O **Python Lucky Spin** é um jogo de caça-níquel desenvolvido em Python, executado diretamente no terminal.

O projeto tem como objetivo praticar conceitos de programação, lógica, organização de código, manipulação de arquivos e persistência de dados.

## 🚀 Funcionalidades

- Interface interativa no terminal.
- Animação dos rolos durante o sorteio.
- Sistema de créditos.
- Sistema de apostas com validação.
- Sorteio de três símbolos.
- Sistema de premiação.
- Estatísticas da sessão.
- Resumo ao encerrar a sessão.
- Histórico completo das rodadas.
- Persistência do histórico utilizando JSON.
- Numeração contínua das rodadas entre diferentes execuções.
- Salvamento automático após cada rodada.

## 🎮 Regras do jogo

- O jogador começa com **500 créditos**.
- A aposta mínima é de **25 créditos**.
- O caça-níquel sorteia três símbolos.
- Quando os três símbolos são iguais, o jogador recebe um prêmio equivalente ao dobro da aposta.
- Quando os símbolos são diferentes, o jogador perde o valor apostado.
- O jogo continua enquanto houver créditos suficientes para realizar uma aposta.

### Símbolos disponíveis

🍒 Cereja | 🍋 Limão | 🔔 Sino | 💎 Diamante | 🍀 Trevo

## 📊 Estatísticas

Durante cada sessão, o programa acompanha:

- Quantidade de rodadas realizadas.
- Número de vitórias.
- Número de derrotas.
- Total apostado.
- Total recebido em prêmios.
- Saldo final da sessão.

## 💾 Persistência de dados

O projeto utiliza arquivos JSON para armazenar o histórico das partidas.

Cada rodada registrada contém:

- Número da rodada.
- Valor da aposta.
- Símbolos sorteados.
- Resultado.
- Valor do prêmio.
- Saldo após a rodada.

O histórico permanece salvo mesmo depois que o programa é encerrado.

**Observação:** nesta versão, somente o histórico é persistido. O saldo inicial e as estatísticas são reiniciados a cada nova execução.

## 🛠️ Tecnologias utilizadas

- Python
- `random` — sorteio dos símbolos.
- `time` — controle de pausas e animações.
- `json` — leitura e gravação do histórico.
- `os` — suporte a operações com o sistema operacional.

## ▶️ Como executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/OtavioMarianoCamargoDuarte/python-lucky-spin.git
   ```

2. Entre na pasta do projeto:

   ```bash
   cd python-lucky-spin
   ```

3. Execute o programa:

   ```bash
   python main.py
   ```

O arquivo `historico.json` será criado automaticamente quando a primeira rodada for registrada.

## 🎯 Objetivo educacional

Este projeto está sendo desenvolvido de maneira incremental, com o propósito de consolidar conhecimentos em Python e desenvolver habilidades utilizadas no desenvolvimento de software.

Entre os conceitos praticados estão:

- Variáveis, estruturas condicionais e laços de repetição.
- Funções e organização do código.
- Listas e dicionários.
- Tratamento de exceções.
- Manipulação de arquivos.
- Serialização e desserialização com JSON.
- Persistência de dados.
- Controle de versão com Git e GitHub.

## 📌 Versão atual

**V0.5 — Interface aprimorada e persistência do histórico com JSON.**

O projeto continuará evoluindo com novos recursos e melhorias, incluindo estudos futuros de banco de dados SQLite.