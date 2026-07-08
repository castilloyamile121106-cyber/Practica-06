import math

# ==========================
# GENERADOR CONGRUENCIAL
# ==========================

def metodoCongruencial(semilla, a, c, m, cantidad):

    numeros = []

    for i in range(cantidad):
        semilla = (a * semilla + c) % m
        ri = semilla / m
        numeros.append(ri)

    return numeros


# ==========================
# PRUEBA DE PROMEDIOS
# ==========================

def pruebaPromedios(numeros):

    n = len(numeros)

    promedio = sum(numeros) / n

    z = ((promedio - 0.5) * math.sqrt(12 * n))

    print("\n===== PRUEBA DE PROMEDIOS =====")
    print("Promedio:", promedio)
    print("Z:", z)

    if -1.96 <= z <= 1.96:
        print("PASA LA PRUEBA")
    else:
        print("NO PASA LA PRUEBA")


# ==========================
# PRUEBA DE FRECUENCIAS
# ==========================

def pruebaFrecuencias(numeros):

    intervalos = [0] * 10

    for numero in numeros:

        indice = int(numero * 10)

        if indice == 10:
            indice = 9

        intervalos[indice] += 1

    fe = len(numeros) / 10

    chi = 0

    for fo in intervalos:

        chi += ((fo - fe) ** 2) / fe

    print("\n===== PRUEBA DE FRECUENCIAS =====")

    for i in range(10):

        print(f"Intervalo {i/10:.1f}-{(i+1)/10:.1f}: {intervalos[i]}")

    print("Chi Cuadrada:", chi)


# ==========================
# CLASIFICACIÓN PARA PÓKER
# ==========================

def clasificar(numero):

    cadena = f"{numero:.5f}".split(".")[1]

    conteo = {}

    for digito in cadena:

        conteo[digito] = conteo.get(digito, 0) + 1

    valores = sorted(conteo.values())

    if valores == [1,1,1,1,1]:
        return "Todos diferentes"

    elif valores == [1,1,1,2]:
        return "Un par"

    elif valores == [1,2,2]:
        return "Dos pares"

    elif valores == [1,1,3]:
        return "Tercia"

    elif valores == [2,3]:
        return "Full"

    elif valores == [1,4]:
        return "Poker"

    elif valores == [5]:
        return "Quintilla"

    return "Otro"


# ==========================
# PRUEBA DE PÓKER
# ==========================

def pruebaPoker(numeros):

    categorias = {}

    for numero in numeros:

        tipo = clasificar(numero)

        categorias[tipo] = categorias.get(tipo, 0) + 1

    print("\n===== PRUEBA DE PÓKER =====")

    for categoria, cantidad in categorias.items():

        print(categoria, ":", cantidad)


# ==========================
# PRUEBA DE CORRIDAS
# ==========================

def pruebaCorridas(numeros):

    signos = []

    for i in range(len(numeros)-1):

        if numeros[i+1] > numeros[i]:
            signos.append("+")
        else:
            signos.append("-")

    corridas = 1

    for i in range(len(signos)-1):

        if signos[i] != signos[i+1]:
            corridas += 1

    n = len(numeros)

    media = (2*n - 1) / 3

    varianza = (16*n - 29) / 90

    z = (corridas - media) / math.sqrt(varianza)

    print("\n===== PRUEBA DE CORRIDAS =====")
    print("Signos:", signos)
    print("Corridas:", corridas)
    print("Z:", z)

    if -1.96 <= z <= 1.96:
        print("PASA LA PRUEBA")
    else:
        print("NO PASA LA PRUEBA")


# ==========================
# PROGRAMA PRINCIPAL
# ==========================

semilla = 9825

numeros = metodoCongruencial(semilla, 45, 23, 512, 20)

print("Números generados:\n")

for i, numero in enumerate(numeros, start=1):
    print(f"{i}. {numero}")

pruebaPromedios(numeros)
pruebaFrecuencias(numeros)
pruebaPoker(numeros)
pruebaCorridas(numeros)