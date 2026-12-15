pipeline {

    agent any

    environment {
        APP_PORT = '8000'
        APP_NAME = 'ShopNest'
        DJANGO_SECRET_KEY = credentials('DJANGO_SECRET_KEY')
    }

    stages {

        stage('Git Checkout') {
            steps {
                echo 'Downloading ShopNest source code...'

                git branch: 'master', url: 'https://github.com/Sushmaa123/Shop_Nest.git'
            }
        }

        stage('Python Setup') {
            steps {
                echo 'Creating Python virtual environment...'

                sh 'python3 -m venv venv'
            }
        }

        stage('Install Dependencies') {
            steps {
                echo 'Installing Python dependencies...'

                sh '''
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Database Migration') {
            steps {
                echo 'Applying Django migrations...'

                sh '''
                    . venv/bin/activate
                    python manage.py migrate
                '''
            }
        }

        stage('Seed Products') {
            steps {
                echo 'Adding products to database...'
                sh '''
                      . venv/bin/activate
                     python manage.py seed_products
                 '''
            }
   }

        stage('Django Application Check') {
            steps {
                echo 'Checking Django application...'

                sh '''
                    . venv/bin/activate
                    python manage.py check
                '''
            }
        }

        stage('Run Tests') {
            steps {
                echo 'Running Django tests...'

                sh '''
                    . venv/bin/activate
                    python manage.py test
                '''
            }
        }

        stage('Deploy Application') {
    steps {
        echo 'Starting ShopNest application...'

        sh '''
            . venv/bin/activate

            nohup python manage.py runserver 0.0.0.0:8000 \
            > shopnest.log 2>&1 &

            sleep 10

            curl -f http://13.232.31.44:8000/
        '''
    }
}
    }

    post {

        success {
            echo 'ShopNest application deployed successfully!'
            echo 'Application URL: http://13.232.31.44:8000'
        }

        failure {
            echo 'ShopNest deployment failed!'
        }
    }
}
