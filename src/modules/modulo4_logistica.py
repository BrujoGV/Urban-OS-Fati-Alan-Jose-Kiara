"""Modulo 4 - Logistica Operativa (Programacion Dinamica y Poda).

mochila_dp: Mochila 0/1 para cargar el camion de rescate (cada suministro va completo o no va).
    Tiempo  O(n * W)   n suministros, W capacidad
    Espacio O(n * W)   la tabla completa, para poder reconstruir la seleccion
"""


def mochila_dp(suministros, capacidad):
    n = len(suministros)
    capacidad = max(capacidad, 0)
    # dp[i][w] = mejor valor con los primeros i suministros y w kg
    dp = [[0] * (capacidad + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        peso = suministros[i - 1]["peso"]
        valor = suministros[i - 1]["valor"]
        for w in range(capacidad + 1):
            dp[i][w] = dp[i - 1][w]  # no llevarlo
            if peso <= w:
                # llevarlo y llenar lo que sobra solo con los anteriores
                dp[i][w] = max(dp[i][w], valor + dp[i - 1][w - peso])

    # regresar por la tabla para saber cuales se llevaron
    elegidos = []
    w = capacidad
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            elegidos.append(suministros[i - 1])
            w -= suministros[i - 1]["peso"]
    elegidos.reverse()

    return {
        "seleccion": [s["id"] for s in elegidos],
        "valor_total": dp[n][capacidad],
        "peso_total": sum(s["peso"] for s in elegidos),
    }
