"""Orquestador: ejecuta las seis fases en orden."""
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent / "scripts"

for notebook in sorted(SCRIPTS.glob("[1-6]_*.ipynb")):
    print("Ejecutando", notebook.name, flush=True)
    subprocess.run([sys.executable, "-m", "nbconvert", "--to", "notebook", "--execute", "--inplace",
                    str(notebook)], check=True)
print("Flujo completo terminado")
