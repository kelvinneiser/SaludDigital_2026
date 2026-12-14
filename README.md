# 🏦 Proyecto Big Data – Análisis de Pacientes, MongoDB y GitHub

## 📘 Descripción general
Caso del **Centro Médico Bienestar 2026**: se simulan datos de pacientes, se limpian con un proceso ETL, se almacenan en MongoDB y se visualizan. El proyecto se versiona con Git y GitHub y se valida con Jenkins.

> Todos los datos son **ficticios**, generados con una semilla fija.

## 🚀 Fases
| Fase | Notebook | Resultado |
|---|---|---|
| 1. Carpetas | `scripts/1_Crear_Carpetas.ipynb` | Estructura del proyecto |
| 2. Esquema | `scripts/2_Crear_Estructura.ipynb` | `data/base.csv` |
| 3. Generación | `scripts/3_Generar_Data_Pacientes.ipynb` | `data/pacientes.csv` (100 000 registros con errores) |
| 4. ETL | `scripts/4_Proceso_ETL.ipynb` | `database/pacientes_clean.csv` (97 000 registros) |
| 5. MongoDB | `scripts/5_Loading_MongoDB.ipynb` | Base `SaludDigital_2026`, colección `pacientes` |
| 6. Reportes | `scripts/6_Reportes.ipynb` | Gráficos y tabla en `reports/` |

## ⚙️ Ejecución
Requiere Python 3.13 y MongoDB en `localhost:27017` (o la variable de entorno `MONGODB_URI`).

```powershell
python -m venv myenv
.\myenv\Scripts\python.exe -m pip install -r requirements.txt
.\myenv\Scripts\python.exe main.py
```

## 📈 Escalabilidad
| Variable | Por defecto | Uso |
|---|---|---|
| `N_REGISTROS` | `100000` | Volumen a generar (los duplicados son el 3 %) |
| `MONGODB_DB` | `SaludDigital_2026` | Base de destino (por ejemplo, una de pruebas) |
| `MONGODB_URI` | `mongodb://localhost:27017` | Conexión local o a MongoDB Atlas |

- `python main.py 3 4` ejecuta solo algunas fases; un notebook nuevo como `7_Modelo.ipynb` se detecta solo.
- La carga en MongoDB va por lotes de 10 000 documentos y se puede repetir sin duplicar.
- En Jenkins, cada fase es una etapa y las variables anteriores son parámetros de la ejecución.

## 🔁 Integración continua (Jenkins)
El `Jenkinsfile` crea o reutiliza el entorno virtual, instala `requirements.txt` y ejecuta las seis fases como etapas separadas. Funciona en agentes Windows y Linux, revisa GitHub cada 15 minutos y guarda los gráficos como artefactos de cada ejecución.

## 🧹 Reglas de limpieza
- Se eliminan 3 000 registros duplicados.
- `NA` y los vacíos se tratan como nulos.
- Se unifican mayúsculas, espacios, valores de sexo y los dos formatos de fecha.
- Los textos faltantes quedan como **No especificado**, para no inflar ninguna categoría.
- Edad inválida o faltante: mediana. Monto inválido o faltante: mediana del servicio.
- Las fechas faltantes (1 934) quedan vacías.

## 📊 Resultados
![Pacientes por servicio](reports/pacientes_atendidos_por_servicio.png)
![Distribución por sexo](reports/distribución_por_sexo.png)
![Distribución de edades](reports/distribución_de_edades.png)
![Promedio de montos por distrito](reports/promedio_de_montos_por_distrito.png)

## ✅ Conclusiones
1. **Medicina General** es el servicio con más atenciones (26 772, el 27,6 %), seguido de Pediatría y Odontología.
2. **Odontología** acumula el mayor monto total (S/ 2,38 millones). Cardiología, con menos pacientes, casi la iguala (S/ 2,23 millones) por su tarifa más alta.
3. El 54,6 % de los pacientes son mujeres, el 43,4 % hombres y el 2,1 % no especifica.
4. La edad mediana es de 38 años y la mitad de los pacientes tiene entre 26 y 49.
5. El monto promedio casi no cambia entre distritos (S/ 145 a S/ 147): la diferencia entre ellos está en el número de pacientes, con Surco y Miraflores a la cabeza.

**Limitaciones:** los datos son simulados, así que las conclusiones ilustran el método y no describen a un centro real. El pico de edades entre 35 y 40 años se debe en parte a rellenar con la mediana.

## 🗂️ Estructura
```
SaludDigital_2026/
├── data/        base.csv, pacientes.csv
├── database/    pacientes_clean.csv
├── reports/     gráficos y tabla
├── scripts/     notebooks 1 a 6
├── ci/          capturas de Jenkins
├── git/         capturas de los commits
├── main.py      orquestador
├── Jenkinsfile  integración continua
└── requirements.txt
```

## 👨‍🏫 Autor
Kelvin Carrasco Guevara
