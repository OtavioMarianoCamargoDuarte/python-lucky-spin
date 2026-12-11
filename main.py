
from random import choice
from time import sleep

# CONFIGURAÇÕES DO JOGO

nome_do_jogo = 'PYTHON LUCKY SPIN'
simbolos = ["🍒", "🍋", "🔔", "💎", "🍀"]
creditos = 500
aposta_minima = 25
linha = "=" * 36

# CABEÇALHO

print(linha)
print(nome_do_jogo.center(36))
print(linha)
print(f"Saldo inicial: {creditos} créditos")
print()

# MENU INICIAL

iniciar_jogo = False

while True:
    print("O que deseja fazer?")
    print("[1] Iniciar jogo")
    print("[2] Sair")

    escolha = input("Escolha: ").strip()

    if escolha == "1":
        iniciar_jogo = True
        break

    elif escolha == "2":
        break

    else:
        print("\nOpção inválida. Escolha 1 ou 2.\n")

# RODADAS DO JOGO

if iniciar_jogo:

    while creditos >= aposta_minima:

        print("\n" + linha)
        print("NOVA RODADA".center(36))
        print(linha)
        print(f"Saldo disponível: {creditos} créditos")

        # VALOR DA APOSTA

        try:
            valor_aposta = int(input("Valor da aposta: "))
        except ValueError:
            print("Digite um número inteiro válido.")
            continue

        if not aposta_minima <= valor_aposta <= creditos:
            print(
                f"Aposta inválida. Mínimo: {aposta_minima} | "
                f"Máximo: {creditos} créditos."
            )
            continue

        # DESCONTO DA APOSTA

        creditos -= valor_aposta

        # GIRO DOS SÍMBOLOS

        print("\nGirando...")
        sleep(1)

        simbolo1 = choice(simbolos)
        simbolo2 = choice(simbolos)
        simbolo3 = choice(simbolos)

        print()
        print(f"   | {simbolo1} | {simbolo2} | {simbolo3} |")
        print()

        # RESULTADO

        if simbolo1 == simbolo2 == simbolo3:
            premio = valor_aposta * 2
            creditos += premio

            print("🎉 PARABÉNS! VOCÊ VENCEU!")
            print(f"Prêmio recebido: {premio} créditos")

        else:
            print("Você não ganhou desta vez.")
            print(f"Valor perdido: {valor_aposta} créditos")

        # SALDO ATUALIZADO

        print(linha)
        print(f"Saldo atual: {creditos} créditos")
        print(linha)

        # VERIFICA SE AINDA PODE JOGAR

        if creditos < aposta_minima:
            print("\nCréditos insuficientes para outra rodada.")
            break

        # DECISÃO DE CONTINUAR

        while True:
            escolha_continua = input(
                "\nDeseja continuar? [S/N]: "
            ).strip().upper()

            if escolha_continua in ("S", "N"):
                break

            print("Resposta inválida. Digite S ou N.")

        if escolha_continua == "N":
            break

# ENCERRAMENTO

print("\n" + linha)
print("FIM DE JOGO".center(36))
print(linha)
print(f"Saldo final: {creditos} créditos")
print("Obrigado por jogar!")
print(linha)
