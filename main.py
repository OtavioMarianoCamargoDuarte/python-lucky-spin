
from random import choice
from time import sleep

# CONFIGURAÇÕES DO JOGO

nome_do_jogo = 'Python Lucky Spin'
simbolos = ["🍒", "🍋", "🔔", "💎", "🍀"]

# MENU INICIAL

print("=" * len(nome_do_jogo))
print(nome_do_jogo)
print("=" * len(nome_do_jogo))

print('Seja bem-vindo ao melhor cassino do Brasil.')
print()

print('.: Iniciar jogo :.')
print('[1] - SIM')
print('[2] - NÃO')

while True:
    escolha = input('> ')

    if escolha == "1":
        print('... BOA SORTE ...')
        break

    elif escolha == "2":
        print('Finalizando jogo...')
        break

    else:
        print('Opção inválida. Tente novamente.')

# EXECUÇÃO DO JOGO

if escolha == "1":
    while True:
        simbolo1 = choice(simbolos)
        simbolo2 = choice(simbolos)
        simbolo3 = choice(simbolos)

        sleep(1)
        print(f'/ {simbolo1} / {simbolo2} / {simbolo3} /')

        if simbolo1 == simbolo2 and simbolo2 == simbolo3:
            print('BLIN BLIN BLIN BLIN')
            print('VOCÊ VENCEU !!!')
            break

        else:
            print('===============')
            print('VOCÊ PERDEU !!!')
            print('===============')

        escolha_continua = input('Continuar? [S/N]: ').upper()

        while escolha_continua not in ["S", "N"]:
            print('Opção inválida. Digite S ou N.')
            escolha_continua = input('Continuar? [S/N]: ').upper()

        if escolha_continua == "N":
            print('Obrigado por jogar.')
            break
