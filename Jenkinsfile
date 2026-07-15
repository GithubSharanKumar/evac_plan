pipeline {

    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                url: 'https://github.com/GithubSharanKumar/evac_plan.git'
            }
        }


        stage('Build Docker Image') {
            steps {
                bat 'docker build -t evacuation-planner:latest .'
            }
        }


        stage('Stop Old Container') {
            steps {
                bat '''
                docker stop evacuation-container || exit 0
                docker rm evacuation-container || exit 0
                '''
            }
        }


        stage('Run Container') {
            steps {
                bat '''
                docker run -d -p 5000:5000 --name evacuation-container evacuation-planner:latest
                '''
            }
        }

    }


    post {

        success {
            echo 'Deployment Successful'
        }

        failure {
            echo 'Deployment Failed'
        }

    }

}