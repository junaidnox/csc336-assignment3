pipeline {
    agent any

    environment {
        NETWORK_NAME = 'csc336-net'
        DB_CONTAINER = 'mysql-db'
        APP_CONTAINER = 'web-app'
        APP_IMAGE = 'csc336-webapp:latest'
        TEST_IMAGE = 'csc336-selenium:latest'
    }

    stages {
        stage('Stage 1: Code Linting') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                    flake8 app.py tests/test_selenium.py --max-line-length=100
                '''
            }
        }

        stage('Stage 2: Code Build') {
            steps {
                sh '''
                    . venv/bin/activate
                    python -m py_compile app.py tests/test_selenium.py
                '''
            }
        }

        stage('Stage 3: Containerized Deployment') {
            steps {
                sh '''
                    docker rm -f ${APP_CONTAINER} ${DB_CONTAINER} || true
                    docker network create ${NETWORK_NAME} || true

                    docker run -d --name ${DB_CONTAINER} --network ${NETWORK_NAME} \
                        -e MYSQL_ROOT_PASSWORD=rootpass \
                        -e MYSQL_DATABASE=tasksdb \
                        mysql:8.0

                    echo "Waiting 20s for MySQL initialization..."
                    sleep 20

                    docker build -t ${APP_IMAGE} .
                    docker run -d --name ${APP_CONTAINER} --network ${NETWORK_NAME} \
                        -p 5000:5000 \
                        -e DB_HOST=${DB_CONTAINER} \
                        -e DB_USER=root \
                        -e DB_PASSWORD=rootpass \
                        -e DB_NAME=tasksdb \
                        ${APP_IMAGE}

                    sleep 5
                    curl -f http://localhost:5000/
                '''
            }
        }

        stage('Stage 4: Containerized Selenium Testing') {
            steps {
                sh '''
                    mkdir -p reports
                    docker build -f Dockerfile.selenium -t ${TEST_IMAGE} .
                    docker run --rm --network ${NETWORK_NAME} \
                        -e APP_URL=http://${APP_CONTAINER}:5000 \
                        -v ${WORKSPACE}/reports:/reports \
                        ${TEST_IMAGE}
                '''
            }
            post {
                always {
                    junit 'reports/report.xml'
                    archiveArtifacts artifacts: 'reports/report.xml', allowEmptyArchive: true
                }
            }
        }
    }

    post {
        always {
            emailext(
                to: 'junaidasgharkpt@gmail.com',
                subject: "Jenkins Build #${env.BUILD_NUMBER} - ${currentBuild.currentResult}",
                body: """Build Number: ${env.BUILD_NUMBER}
Status: ${currentBuild.currentResult}
Build URL: ${env.BUILD_URL}""",
                attachmentsPattern: 'reports/report.xml'
            )
        }
    }
}
