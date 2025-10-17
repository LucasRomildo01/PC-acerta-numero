import random


def obter_resposta():
    while True:
        resposta = input("Meu palpite é baixo ou alto? ")
        resposta = resposta.strip().lower()
        if resposta == "baixo" or resposta == "alto" or resposta == "correto":
            return resposta


numero_secreto = random.randint(1, 100)

print("Pensei em um número entre 1 e 100. Tente adivinhar!")

minimo = 1
maximo = 100

while True:
    palpite = (minimo + maximo) // 2
    print("Eu acho que o número é", palpite)
    resposta = obter_resposta()
    if resposta == "correto":
        print("Eu acertei! O número era", palpite)
        break
    elif resposta == "baixo":
        minimo = palpite + 1
    elif resposta == "alto":
        maximo = palpite - 1
    else:
        print("Resposta inválida. Tente novamente!")

    if palpite == numero_secreto:
        print("Eu acertei! O número era", palpite)
        break