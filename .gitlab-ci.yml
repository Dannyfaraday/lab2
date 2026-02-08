# ST7 CI/CD Pipeline Configuration
# GitLab CI/CD Pipeline for Calculator App

variables:
  DOCKER_IMAGE: "dannyfaraday/st7-calculator"  
  DOCKER_TAG: "latest"
  DEPLOY_USER: "deploy"
  DEPLOY_HOST: "st7-deploy"
  DEPLOY_PATH: "/opt/apps"
  APP_PORT: "8080"

stages:
  - build
  - test
  - docker-build
  - docker-push
  - deploy

# Build Application
build-app:
  stage: build
  tags:
    - st7-runner
  script:
    - echo "Building application..."
    - python3 --version
    - pip3 install --user -r requirements.txt
    - echo "Build completed successfully"
  artifacts:
    paths:
      - app.py
      - requirements.txt
    expire_in: 1 hour

# Run Tests
run-tests:
  stage: test
  tags:
    - st7-runner
  dependencies:
    - build-app
  script:
    - echo "Running test suite..."
    - pip3 install --user -r requirements.txt
    - python3 -m pytest test_app.py -v || python3 -m unittest test_app.py -v
    - echo "All tests passed!"
  artifacts:
    reports:
      junit: test-results.xml
    when: always

# Build Docker Image
docker-build-image:
  stage: docker-build
  tags:
    - st7-runner
  dependencies:
    - build-app
  script:
    - echo "Building Docker image..."
    - docker build -t $DOCKER_IMAGE:$DOCKER_TAG .
    - docker build -t $DOCKER_IMAGE:$CI_COMMIT_SHORT_SHA .
    - echo "Docker image built successfully"
    - docker images | grep st7-calculator

# Push to Docker Hub
docker-push-image:
  stage: docker-push
  tags:
    - st7-runner
  dependencies:
    - docker-build-image
  script:
    - echo "Logging into Docker Hub..."
    - echo $DOCKER_PASSWORD | docker login -u $DOCKER_USERNAME --password-stdin
    - echo "Pushing Docker image to registry..."
    - docker push $DOCKER_IMAGE:$DOCKER_TAG
    - docker push $DOCKER_IMAGE:$CI_COMMIT_SHORT_SHA
    - echo "Image pushed successfully"
  only:
    - master
    - main

# Deploy to Production
deploy-production:
  stage: deploy
  tags:
    - st7-runner
  dependencies:
    - docker-push-image
  script:
    - echo "Deploying to production server..."
    # Stop and remove existing container
    - ssh $DEPLOY_USER@$DEPLOY_HOST "docker stop st7-calculator || true"
    - ssh $DEPLOY_USER@$DEPLOY_HOST "docker rm st7-calculator || true"
    # Pull latest image
    - ssh $DEPLOY_USER@$DEPLOY_HOST "docker pull $DOCKER_IMAGE:$DOCKER_TAG"
    # Run new container
    - |
      ssh $DEPLOY_USER@$DEPLOY_HOST "docker run -d \
        --name st7-calculator \
        --restart unless-stopped \
        -p $APP_PORT:8080 \
        -e APP_VERSION=$CI_COMMIT_SHORT_SHA \
        $DOCKER_IMAGE:$DOCKER_TAG"
    # Verify deployment
    - sleep 5
    - ssh $DEPLOY_USER@$DEPLOY_HOST "docker ps | grep st7-calculator"
    - echo "Deployment completed successfully!"
    - echo "Application available at: http://$DEPLOY_HOST:$APP_PORT"
  environment:
    name: production
    url: http://st7-deploy:8080
  only:
    - master
    - main
