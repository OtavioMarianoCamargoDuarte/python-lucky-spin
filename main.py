
from random import choice
from time import sleep

# CONFIGURAÇÕES DO JOGO

nome_do_jogo = 'Python Lucky Spin'
simbolos = ["🍒", "🍋", "🔔", "💎", "🍀"]
creditos = 500

# MENU INICIAL

print("=" * len(nome_do_jogo))
print(nome_do_jogo)
print("=" * len(nome_do_jogo))

print('Seja bem-vindo ao melhor cassino do Brasil.')
print(f'Créditos: {creditos}')
print()

print('.: Iniciar jogo :.')
print('[1] - SIM')
print('[2] - NÃO')

while True:
    escolha = input('Escolha: ')

    if escolha == "1":
        valor_aposta = int(input('Valor da aposta (Min: 25 créditos): '))

        if 25 <= valor_aposta <= creditos:
            creditos -= valor_aposta
            print('... BOA SORTE ...')
            break

        else:
            print('Valor inválido. Verifique o mínimo e seu saldo.')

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
            creditos += valor_aposta + (valor_aposta / 2)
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
