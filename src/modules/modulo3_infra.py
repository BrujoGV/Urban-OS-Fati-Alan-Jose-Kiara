"""Modulo 3 - Infraestructura y Evacuacion (Arboles y Flujo).

kruskal_mst: red de fibra optica de menor costo (usa 'distancia', ignora 'un_sentido').
    Tiempo  O(E log E)  por ordenar las calles
    Espacio O(V + E)
"""


def find(padre, x):
    # subir hasta la raiz
    raiz = x
    while padre[raiz] != raiz:
        raiz = padre[raiz]
    # que todos apunten directo a la raiz
    while padre[x] != raiz:
        siguiente = padre[x]
        padre[x] = raiz
        x = siguiente
    return raiz


def kruskal_mst(nodos, calles):
    # al inicio cada nodo es su propio grupo
    padre = {n["id"]: n["id"] for n in nodos}

    elegidas = []
    costo_total = 0
    # de la calle mas barata a la mas cara
    for calle in sorted(calles, key=lambda c: c["distancia"]):
        u = calle["origen"]
        v = calle["destino"]
        raiz_u = find(padre, u)
        raiz_v = find(padre, v)
        if raiz_u == raiz_v:
            continue  # ya estaban conectados, seria un ciclo
        padre[raiz_u] = raiz_v  # juntar los dos grupos
        elegidas.append({"origen": u, "destino": v, "distancia": calle["distancia"]})
        costo_total += calle["distancia"]

    return {
        "aristas": elegidas,
        "costo_total": costo_total,
        # un arbol de n nodos tiene n-1 aristas
        "conexo": len(elegidas) == max(len(nodos) - 1, 0),
    }
