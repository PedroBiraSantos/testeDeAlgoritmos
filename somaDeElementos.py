import time
import random

lista = [random.randint(1, 100) for _ in range(1000)]


# Soma Sequencial
def somaSequencial(lista):
    inicio = time.perf_counter()

    soma = 0
    for x in lista:
        soma += x

    fim = time.perf_counter()

    print(f"Soma Iterativa = {soma}")
    print(f"Tempo: {fim - inicio:.8f} segundos\n")
    return soma


# Soma com divisão
def somaDivisao(lista):
    inicio = time.perf_counter()

    def dividir(lst):
        if len(lst) == 0:
            return 0
        if len(lst) == 1:
            return lst[0]

        meio = len(lst) // 2
        esquerda = dividir(lst[:meio])
        direita = dividir(lst[meio:])
        return esquerda + direita

    soma = dividir(lista)

    fim = time.perf_counter()

    print(f"Soma Recursiva = {soma}")
    print(f"Tempo: {fim - inicio:.8f} segundos\n")
    return soma


# Executar ambos
somaSequencial(lista)
somaDivisao(lista)
