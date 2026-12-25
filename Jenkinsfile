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
        stage('setup python'){
            steps{
                bat '"%PYTHON%" --version'
            }
        }
        stage('extract'){
            steps{
                bat '"%PYTHON%" extract.py'
            }
        }
    }
    post{
        always{
            echo 'Pipeline completed'
        }
    }
}