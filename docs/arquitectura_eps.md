# Arquitectura de Entradas, Procesos y Salidas (EPS) — Urban OS

Este documento define la arquitectura base del sistema y los **contratos de integración** para que cada ingeniero implemente su parte en su propia rama y se conecte sin fricciones al orquestador `main.py`.

---

## 1. Diagrama de Flujo EPS

```mermaid
flowchart LR
    subgraph Entradas["Entradas (E) — Datasets Dinámicos"]
        E1["sample_data.json (validación / CI)"]
        E2["nodos.csv / calles.csv / traffic_logs.txt (Data & QA)"]
    end

    subgraph Ingesta["Capa de Ingesta (Data & QA Engineer)"]
        DL["src/core/data_loader.py\ncargar_dataset_urbano(ruta)"]
    end

    subgraph Procesos["Procesos (P) — Núcleo Algorítmico"]
        M1["Módulo 1 (Core 2)\nsrc/modules/modulo1_cadenas.py\nTrie + KMP/Manacher"]
        M2["Módulo 2 (Core 1)\nsrc/modules/modulo2_ruteo.py\nDijkstra + DAG"]
        M3["Módulo 3 (Core 1)\nsrc/modules/modulo3_infra.py\nKruskal + Flujo Máximo"]
        M4["Módulo 4 (Core 2)\nsrc/modules/modulo4_logistica.py\nMochila 0/1 + TSP B&B"]
    end

    subgraph Orquestador["Orquestación y Salidas (S) — Integration Architect"]
        CLI["main.py + src/core/eps_contratos.py"]
        OUT["Consola CLI + output/*.json (resultados y tiempos ms)"]
    end

    E1 & E2 --> DL
    DL --> CLI
    CLI --> M1 & M2 & M3 & M4
    M1 & M2 & M3 & M4 --> CLI --> OUT
```

---

## 2. Contratos de Interfaz para Pull Requests

Para que `main.py` invoque automáticamente cada módulo al hacer merge a `main`, los módulos deben respetar las siguientes rutas y firmas:

### Data & QA Engineer (`src/core/data_loader.py`)
- `cargar_dataset_urbano(ruta: str) -> dict`
  Debe devolver un diccionario con al menos: `nodos`, `calles`, `catalogo_calles`, `traffic_log_sample`, `patron_anomalo`, `capacidad_camion`, `suministros`, `nodos_tsp`.

### Core 2 — Módulo 1 (`src/modules/modulo1_cadenas.py`)
- `construir_trie(catalogo: list[str]) -> Any`
- `autocompletar_trie(trie: Any, prefijo: str, top_n: int = 5) -> list[str]`
- `buscar_patron_kmp(texto: str, patron: str) -> dict`

### Core 1 — Módulo 2 (`src/modules/modulo2_ruteo.py`)
- `dijkstra(nodos: list[dict], calles: list[dict], origen: int, destino: int) -> dict`
- `ruteo_dag(nodos: list[dict], calles: list[dict], origen: int, destino: int) -> dict`

### Core 1 — Módulo 3 (`src/modules/modulo3_infra.py`)
- `kruskal_mst(nodos: list[dict], calles: list[dict]) -> dict`
- `flujo_maximo(nodos: list[dict], calles: list[dict], fuente: int, sumidero: int) -> dict`

### Core 2 — Módulo 4 (`src/modules/modulo4_logistica.py`)
- `mochila_dp(suministros: list[dict], capacidad: int) -> dict`
- `tsp_branch_and_bound(nodos: list[dict], nodos_tsp: list[int]) -> dict`

---

## 3. Formato Estándar de Salida (`output/*.json`)

Todo proceso ejecutado desde `main.py` se envuelve mediante `construir_paquete_salida()` en `src/core/eps_contratos.py`:

```json
{
  "modulo": "modulo_2",
  "algoritmo": "Dijkstra + DAG",
  "entrada": {"origen": 1, "destino": 4},
  "tiempo_ms": 0.042,
  "resultado": {}
}
```
