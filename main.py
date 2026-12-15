
import json
import os
from random import choice
from time import sleep

# ==================================================
# CONFIGURAÇÕES DO JOGO
# ==================================================

NOME_DO_JOGO = "PYTHON LUCKY SPIN"

SIMBOLOS = ["🍒", "🍋", "🔔", "💎", "🍀"]

CREDITOS_INICIAIS = 500
APOSTA_MINIMA = 25

LINHA = "=" * 48

# CORES DO TERMINAL

VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
CIANO = "\033[96m"
MAGENTA = "\033[95m"
BRANCO = "\033[97m"
RESET = "\033[0m"


# ==================================================
# CARREGAMENTO E SALVAMENTO DO HISTÓRICO
# ==================================================

def carregar_historico():
    try:
        with open("historico.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    except FileNotFoundError:
        return []


def salvar_historico(historico):
    with open("historico.json", "w", encoding="utf-8") as arquivo:
        json.dump(historico, arquivo, ensure_ascii=False, indent=4)


# ==================================================
# FUNÇÕES DE EXIBIÇÃO
# ==================================================

def exibir_titulo():
    print()
    print(MAGENTA + LINHA)
    print("🎰 " + NOME_DO_JOGO.center(42) + " 🎰")
    print(LINHA + RESET)
    print()


def exibir_secao(titulo):
    print()
    print(CIANO + LINHA)
    print(titulo.center(48))
    print(LINHA + RESET)


def exibir_creditos(creditos):
    print(f"{AMARELO}💰 Créditos disponíveis: {creditos}{RESET}")


def pausar():
    input(f"\n{BRANCO}Pressione ENTER para continuar...{RESET}")


# ==================================================
# FUNÇÕES DO JOGO
# ==================================================

def realizar_aposta(creditos):
    while True:
        try:
            aposta = int(input(f"\n{CIANO}Digite o valor da aposta: {RESET}"))

        except ValueError:
            print(f"{VERMELHO}Digite um número inteiro válido.{RESET}")
            continue

        if aposta < APOSTA_MINIMA:
            print(
                f"{VERMELHO}A aposta mínima é de "
                f"{APOSTA_MINIMA} créditos.{RESET}"
            )

        elif aposta > creditos:
            print(f"{VERMELHO}Você não possui créditos suficientes.{RESET}")

        else:
            return aposta


def girar_simbolos():
    print(f"\n{AMARELO}Girando os rolos...{RESET}")

    for _ in range(3):
        print(f"      {choice(SIMBOLOS)}   {choice(SIMBOLOS)}   {choice(SIMBOLOS)}")
        sleep(0.35)

    simbolos_sorteados = [
        choice(SIMBOLOS),
        choice(SIMBOLOS),
        choice(SIMBOLOS)
    ]

    print()
    print(MAGENTA + "       ┌──────┬──────┬──────┐")
    print(
        f"       │  {simbolos_sorteados[0]}  │"
        f"  {simbolos_sorteados[1]}  │"
        f"  {simbolos_sorteados[2]}  │"
    )
    print("       └──────┴──────┴──────┘" + RESET)

    return simbolos_sorteados


def verificar_resultado(simbolos_sorteados, aposta):
    if simbolos_sorteados[0] == simbolos_sorteados[1] == simbolos_sorteados[2]:
        premio = aposta * 2
        resultado = "Vitória"

        print(f"\n{VERDE}🎉 PARABÉNS! VOCÊ VENCEU! 🎉{RESET}")
        print(f"{VERDE}Prêmio recebido: {premio} créditos{RESET}")

    else:
        premio = 0
        resultado = "Derrota"

        print(f"\n{VERMELHO}Não foi desta vez!{RESET}")
        print(f"{VERMELHO}Você perdeu {aposta} créditos.{RESET}")

    return resultado, premio


def registrar_rodada(historico, numero_rodada, aposta, simbolos_sorteados, resultado, premio, saldo):

    registro = {
        "rodada": numero_rodada,
        "aposta": aposta,
        "simbolos": simbolos_sorteados,
        "resultado": resultado,
        "premio": premio,
        "saldo": saldo
    }

    historico.append(registro)


# ==================================================
# ESTATÍSTICAS DA SESSÃO
# ==================================================

def exibir_resumo(rodadas, vitorias, derrotas, total_apostado, total_premios, creditos):

    exibir_secao("📊 RESUMO DA SESSÃO")

    print(f"Rodadas realizadas:       {rodadas}")
    print(f"{VERDE}Vitórias:                  {vitorias}{RESET}")
    print(f"{VERMELHO}Derrotas:                  {derrotas}{RESET}")
    print()
    print(f"Total apostado:            {total_apostado} créditos")
    print(f"Total recebido em prêmios: {total_premios} créditos")
    print(LINHA)
    print(f"{AMARELO}Saldo final:               {creditos} créditos{RESET}")
    print(LINHA)


# ==================================================
# EXIBIÇÃO DO HISTÓRICO
# ==================================================

def exibir_historico(historico):
    exibir_secao("📜 HISTÓRICO DE RODADAS")

    if not historico:
        print("Nenhuma rodada registrada.")
        return

    for rodada in historico:
        if rodada["resultado"] == "Vitória":
            cor = VERDE
        else:
            cor = VERMELHO

        simbolos = rodada["simbolos"]

        print(f"\n{CIANO}RODADA Nº {rodada['rodada']}{RESET}")
        print(f"Símbolos: {simbolos[0]} | {simbolos[1]} | {simbolos[2]}")
        print(f"Aposta: {rodada['aposta']} créditos")
        print(f"Resultado: {cor}{rodada['resultado']}{RESET}")
        print(f"Prêmio: {rodada['premio']} créditos")
        print(f"Saldo: {rodada['saldo']} créditos")
        print("-" * 48)


# ==================================================
# PROGRAMA PRINCIPAL
# ==================================================

historico = carregar_historico()

if historico:
    proximo_numero_historico = historico[-1]["rodada"] + 1
else:
    proximo_numero_historico = 1

creditos = CREDITOS_INICIAIS

total_rodadas = 0
total_vitorias = 0
total_derrotas = 0
total_apostado = 0
total_premios = 0

exibir_titulo()

print(f"Bem-vindo ao {NOME_DO_JOGO}!")
print(f"Você começa com {AMARELO}{creditos} créditos.{RESET}")
print(f"Aposta mínima: {APOSTA_MINIMA} créditos.")

# MENU INICIAL

while True:
    exibir_secao("MENU PRINCIPAL")

    print("[1] Iniciar jogo")
    print("[2] Consultar histórico")
    print("[0] Sair")

    opcao = input(f"\n{CIANO}Escolha uma opção: {RESET}").strip()

    if opcao == "1":
        break

    elif opcao == "2":
        exibir_historico(historico)
        pausar()

    elif opcao == "0":
        print(f"\n{AMARELO}Obrigado por visitar o {NOME_DO_JOGO}!{RESET}")
        exit()

    else:
        print(f"{VERMELHO}Opção inválida!{RESET}")
        sleep(1)


# INÍCIO DA SESSÃO

while creditos >= APOSTA_MINIMA:

    exibir_secao(f"🎰 RODADA Nº {proximo_numero_historico}")

    exibir_creditos(creditos)

    aposta = realizar_aposta(creditos)

    creditos -= aposta
    total_apostado += aposta
    total_rodadas += 1

    simbolos_sorteados = girar_simbolos()

    resultado, premio = verificar_resultado(simbolos_sorteados, aposta)

    creditos += premio
    total_premios += premio

    if resultado == "Vitória":
        total_vitorias += 1
    else:
        total_derrotas += 1

    # REGISTRO DA RODADA

    registrar_rodada(
        historico,
        proximo_numero_historico,
        aposta,
        simbolos_sorteados,
        resultado,
        premio,
        creditos
    )

    proximo_numero_historico += 1

    # SALVAMENTO AUTOMÁTICO

    salvar_historico(historico)

    print()
    exibir_creditos(creditos)

    if creditos < APOSTA_MINIMA:
        print(f"\n{VERMELHO}Créditos insuficientes para continuar.{RESET}")
        break

    while True:
        continuar = input(
            f"\n{CIANO}Deseja jogar novamente? [S/N]: {RESET}"
        ).strip().upper()

        if continuar in ("S", "N"):
            break

        print(f"{VERMELHO}Digite S para continuar ou N para sair.{RESET}")

    if continuar == "N":
        break


# ENCERRAMENTO DA SESSÃO

exibir_resumo(
    total_rodadas,
    total_vitorias,
    total_derrotas,
    total_apostado,
    total_premios,
    creditos
)

exibir_historico(historico)

print()
print(MAGENTA + LINHA)
print("OBRIGADO POR JOGAR!".center(48))
print(LINHA + RESET)
