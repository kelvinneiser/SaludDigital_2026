// Integración continua de SaludDigital_2026.
// Escalable: el volumen y la base de datos son parámetros, cada fase es una etapa,
// funciona en agentes Windows y Linux, y reutiliza el entorno virtual entre ejecuciones.

def ejecutar(String comando) {
    if (isUnix()) { sh comando } else { bat comando }
}

def fase(String numero) {
    ejecutar("\"${env.PY}\" main.py ${numero}")
}

pipeline {
    agent any

    options {
        timeout(time: 2, unit: 'HOURS')
        buildDiscarder(logRotator(numToKeepStr: '20'))
        disableConcurrentBuilds()
    }

    triggers {
        pollSCM('H/15 * * * *')   // revisa GitHub cada 15 minutos
    }

    parameters {
        string(name: 'N_REGISTROS', defaultValue: '100000', description: 'Registros a generar (1000 para pruebas rápidas)')
        string(name: 'MONGODB_DB', defaultValue: 'SaludDigital_2026', description: 'Base de datos de destino en MongoDB')
        string(name: 'PYTHON', defaultValue: 'python', description: 'Intérprete de Python del agente')
    }

    environment {
        N_REGISTROS = "${params.N_REGISTROS}"
        MONGODB_DB  = "${params.MONGODB_DB}"
        PYTHONUTF8  = '1'
        // Jenkins corre como servicio del sistema: Jupyter no puede fijar permisos de Windows a esa cuenta
        JUPYTER_ALLOW_INSECURE_WRITES = 'true'
    }

    stages {
        stage('Entorno') {
            steps {
                script {
                    env.PY = isUnix() ? 'myenv/bin/python' : 'myenv\\Scripts\\python.exe'
                    if (!fileExists(env.PY)) {
                        ejecutar("\"${params.PYTHON}\" -m venv myenv")
                    }
                }
                ejecutar("\"${env.PY}\" -m pip install --quiet -r requirements.txt")
            }
        }
        stage('Fase 1: Carpetas')   { steps { fase('1') } }
        stage('Fase 2: Esquema')    { steps { fase('2') } }
        stage('Fase 3: Generación') { steps { fase('3') } }
        stage('Fase 4: ETL')        { steps { fase('4') } }
        stage('Fase 5: MongoDB')    { steps { fase('5') } }
        stage('Fase 6: Reportes')   { steps { fase('6') } }
    }

    post {
        success {
            archiveArtifacts artifacts: 'reports/*.png, scripts/*.ipynb', fingerprint: true
        }
        failure {
            echo 'El flujo falló: revisa la etapa marcada en rojo.'
        }
    }
}
