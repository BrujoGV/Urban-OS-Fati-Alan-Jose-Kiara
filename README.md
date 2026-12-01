# Urban-OS-Fati-Alan-Jose-Kiara

Repositorio base y arquitectura de integración (**EPS**) para **Urban OS**, desarrollado para la materia de *Análisis y Diseño de Algoritmos Avanzados*.

## Roles del Equipo

| Rol | Responsabilidad Principal | Carpeta / Archivos |
| :--- | :--- | :--- |
| **Integration Architect** | Repositorio, flujo de PRs, CI/CD, arquitectura EPS y orquestador CLI. | `main.py`, `src/core/eps_contratos.py`, `.github/`, `docs/arquitectura_eps.md` |
| **Lead Algorithm Engineer (Core 1)** | Módulos 2 y 3 (Dijkstra, DAG, Kruskal, Flujo Máximo) y sus estructuras base. | `src/modules/modulo2_ruteo.py`, `src/modules/modulo3_infra.py` |
| **Lead Algorithm Engineer (Core 2)** | Módulos 1 y 4 (Trie, KMP/Manacher, Mochila 0/1, TSP Branch & Bound). | `src/modules/modulo1_cadenas.py`, `src/modules/modulo4_logistica.py` |
| **Data & QA Engineer** | Ingesta/limpieza de datasets públicos, pruebas unitarias, benchmarks y reporte QA. | `src/core/data_loader.py`, `tests/`, `docs/reporte_qa.md` |

## Ejecución del Orquestador CLI

```bash
# Ver qué módulos ya están integrados y cuáles siguen pendientes de PR
python main.py --status

# Ejecutar flujo EPS sobre la muestra de validación (exporta a output/urban_os_eps_report.json)
python main.py --batch --dataset data/sample_data.json

# Abrir menú interactivo de consola
python main.py

# Ejecutar pruebas automatizadas
python -m unittest discover -s tests -p "test_*.py" -v
```

## Reglas del Repositorio y Pull Requests

1. **Prohibido hacer `push` directo a `main`.** Todo desarrollo se realiza en ramas (`feature/<algoritmo>`).
2. Los datasets masivos (`.csv`, `.txt` de tráfico, `.osm`, `.geojson`) están bloqueados en `.gitignore`; solo se versiona `data/sample_data.json` para validación y CI.
3. Cada Pull Request hacia `main` ejecuta automáticamente `.github/workflows/ci.yml` y debe cumplir los contratos descritos en [docs/arquitectura_eps.md](docs/arquitectura_eps.md).
4. Únicamente el **Integration Architect** aprueba y hace merge de los Pull Requests a `main`.
