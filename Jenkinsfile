pipeline {
    agent any
    stages {
        stage('Entorno') {
            steps {
                bat 'python -m venv myenv'
                bat 'myenv\\Scripts\\python.exe -m pip install -r requirements.txt'
            }
        }
        stage('Flujo de datos') {
            steps {
                bat 'myenv\\Scripts\\python.exe main.py'
            }
        }
    }
    post {
        success {
            archiveArtifacts artifacts: 'reports/*.png'
        }
    }
}
