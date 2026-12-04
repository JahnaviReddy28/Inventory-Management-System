
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Fetching source code from GitHub'
                checkout scm
            }
        }

        stage('Environment Setup') {
            steps {
                bat '''
                "C:\\Users\\jahna\\AppData\\Local\\Programs\\Python\\Python311\\python.exe" --version
                '''
            }
        }

        stage('Dependency Installation') {
            steps {
                bat '''
                "C:\\Users\\jahna\\AppData\\Local\\Programs\\Python\\Python311\\python.exe" -m pip install -r requirements.txt
                '''
            }
        }

        stage('Testing') {
            steps {
                bat '''
                if not exist reports mkdir reports

                "C:\\Users\\jahna\\AppData\\Local\\Programs\\Python\\Python311\\python.exe" -m pytest --junitxml=reports\\junit.xml --html=reports\\report.html --self-contained-html
                '''
            }
        }

        stage('Application Validation') {
            steps {
                bat '''
                "C:\\Users\\jahna\\AppData\\Local\\Programs\\Python\\Python311\\python.exe" -m compileall -q app.py inventory.py

                if not exist app.py exit /b 1
                if not exist inventory.py exit /b 1

                echo Application validation completed
                '''
            }
        }

        stage('Report Generation') {
            steps {
                echo 'Pytest HTML and JUnit reports generated'
            }
        }

        stage('Build Verification') {
            steps {
                echo 'All CI stages completed successfully'
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true,
                  testResults: 'reports/junit.xml'
        }

        success {
            archiveArtifacts artifacts: 'app.py,inventory.py,requirements.txt,pytest.ini,Jenkinsfile,README.md,tests/**,reports/*.html,reports/*.xml',
                             fingerprint: true
            echo 'Build artifacts archived successfully'
        }

        failure {
            echo 'CI Pipeline failed. Check Console Output.'
        }
    }
}
