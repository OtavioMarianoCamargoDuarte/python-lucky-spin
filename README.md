# Python Lucky Spin

Jogo de caça-níquel desenvolvido em Python para fins educacionais.

O projeto tem como objetivo praticar conceitos fundamentais de programação, como estruturas de repetição, condicionais, tratamento de erros, variáveis, acumuladores, listas, dicionários e geração de valores aleatórios.

## Funcionalidades

- Menu inicial para iniciar ou encerrar o jogo.
- Saldo inicial de 500 créditos.
- Apostas com valor mínimo de 25 créditos.
- Limite máximo de aposta baseado no saldo disponível.
- Sorteio aleatório de três símbolos.
- Premiação quando os três símbolos são iguais.
- Atualização do saldo após cada rodada.
- Validação de entradas do usuário.
- Opção para continuar ou encerrar o jogo.
- Contabilização de vitórias e derrotas.
- Estatísticas da sessão:
  - Total de rodadas realizadas.
  - Total de vitórias.
  - Total de derrotas.
  - Total apostado.
  - Total recebido em prêmios.
  - Saldo final.
- Histórico detalhado das rodadas:
  - Número da rodada.
  - Símbolos sorteados.
  - Valor apostado.
  - Resultado da rodada.
  - Prêmio recebido.

## Regras do jogo

- O jogador começa com 500 créditos.
- A aposta mínima é de 25 créditos.
- O jogador não pode apostar mais do que seu saldo disponível.
- Em caso de vitória, recebe 2 vezes o valor apostado.
- Em caso de derrota, perde o valor apostado.
- O jogo termina quando o jogador decide sair ou não possui créditos suficientes para uma nova rodada.
- Ao finalizar uma partida, o jogo apresenta um resumo com as estatísticas da sessão e o histórico das rodadas realizadas.

**Observação:** O histórico é armazenado em memória durante a execução do programa. Ao encerrar o jogo, os registros são perdidos.

## Tecnologias utilizadas

- Python
- Biblioteca `random`
- Biblioteca `time`

## Como executar

1. Certifique-se de ter o Python instalado.
2. Clone este repositório.
3. Acesse a pasta do projeto.
4. Execute o comando:

```bash
python main.py
```

## Objetivo do projeto

Projeto pessoal desenvolvido para praticar e aprimorar conhecimentos em Python, evoluindo gradualmente por meio da implementação de novas funcionalidades.

## Versão

V0.4