pipeline {
    agent any
    triggers {
        pollSCM('* * * * *')
    }
    options {
        timestamps()
        disableConcurrentBuilds()
    }
    environment {
        IMAGE     = 'ci-demo'
        CONTAINER = 'ci-demo-app'
        HOST_PORT = '5050'
    }
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Test') {
            steps {
                sh 'docker build --target test -t $IMAGE-test:$BUILD_NUMBER .'
            }
        }
        stage('Build') {
            steps {
                sh '''
                    docker build --target runtime \
                        --build-arg APP_VERSION=build-$BUILD_NUMBER \
                        -t $IMAGE:$BUILD_NUMBER -t $IMAGE:latest .
                '''
            }
        }
        stage('Deploy') {
            steps {
                sh '''
                    docker rm -f $CONTAINER || true
                    docker run -d --name $CONTAINER -p $HOST_PORT:5000 \
                        $IMAGE:$BUILD_NUMBER
                '''
            }
        }
        stage('Smoke Test') {
            steps {
                sh '''
                    curl --retry 5 --retry-connrefused --retry-delay 2 -fsS \
                        http://host.docker.internal:$HOST_PORT/healthz
                '''
            }
        }
    }
    post {
        success {
            echo "Build $BUILD_NUMBER deployed at http://localhost:$HOST_PORT"
        }
        failure {
            echo 'Pipeline failed - read the log of the red stage'
        }
    }
}
