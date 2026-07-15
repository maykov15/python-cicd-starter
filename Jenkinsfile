pipeline {
    agent any

    environment {
        VENV_DIR = '.venv'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Create Virtual Environment') {
            steps {
                sh 'python3 -m venv ${VENV_DIR}'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    ${VENV_DIR}/bin/python -m pip install --upgrade pip
                    ${VENV_DIR}/bin/pip install -r requirements-dev.txt
                    ${VENV_DIR}/bin/pip install -e .
                '''
            }
        }

        stage('Lint') {
            steps {
                sh '${VENV_DIR}/bin/ruff check .'
            }
        }

        stage('Formatting Check') {
            steps {
                sh '${VENV_DIR}/bin/black --check .'
            }
        }

        stage('Test') {
            steps {
                sh '${VENV_DIR}/bin/pytest --junitxml=test-results.xml'
            }
            post {
                always {
                    junit 'test-results.xml'
                }
            }
        }

        stage('Smoke Test') {
            steps {
                sh '${VENV_DIR}/bin/python -m hello_app'
            }
        }
    }

    post {
        success {
            echo 'CI pipeline completed successfully.'
        }
        failure {
            echo 'CI pipeline failed. Review the stage logs.'
        }
        always {
            archiveArtifacts artifacts: 'test-results.xml', allowEmptyArchive: true
        }
    }
}
