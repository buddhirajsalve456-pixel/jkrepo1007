pipeline{
    agent any

    environment{
        PYTHON="C:\\Users\\BRANDED PC\\AppData\\Local\\Programs\\Python\\Python313\\python.exe"
    }

    stages{
        stage('Checkout'){
            steps{
                checkout scm
            }
        }
        stage('Setup Python'){
            steps{
                bat '"%PYTHON%" --version'
            }
        }
        stage('Extract'){
            steps{
                bat '"%PYTHON%" extract.py'
            }
        }
    }
    post{
        always{
            echo 'pipelin completed'
        }
        success{
            echo 'Pipeline compelted'
        }
        failure{
            echo 'Pipeline failed'
        }
    }
}