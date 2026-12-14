"""Orquestador del flujo.

    python main.py          ejecuta todas las fases
    python main.py 3 4      ejecuta solo las fases 3 y 4

Detecta solo los notebooks de scripts/ que empiezan por un número:
para añadir una fase basta con crear, por ejemplo, 7_Modelo.ipynb.
"""
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent / "scripts"


def fase(notebook):
    return int(notebook.name.split("_")[0])


notebooks = sorted((nb for nb in SCRIPTS.glob("*_*.ipynb") if nb.name.split("_")[0].isdigit()), key=fase)
pedidas = {int(a) for a in sys.argv[1:]}
if pedidas - {fase(nb) for nb in notebooks}:
    sys.exit(f"Fases inexistentes: {sorted(pedidas - {fase(nb) for nb in notebooks})}")

for notebook in notebooks:
    if pedidas and fase(notebook) not in pedidas:
        continue
    print("Ejecutando", notebook.name, flush=True)
    subprocess.run([sys.executable, "-m", "nbconvert", "--to", "notebook", "--execute", "--inplace",
                    "--ExecutePreprocessor.timeout=-1", str(notebook)], check=True)
print("Listo")
