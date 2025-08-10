#!/usr/bin/env bash
set -e
REGION="us-east-1"  # change
AWS_ACCOUNT_ID="123456789012"  # replace
REPO_NAME="rl-marl-workshop"
IMAGE_TAG="latest"

aws ecr create-repository --repository-name ${REPO_NAME} --region ${REGION} || true

aws ecr get-login-password --region ${REGION} | docker login --username AWS --password-stdin ${AWS_ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com

docker build -t ${REPO_NAME}:${IMAGE_TAG} .
docker tag ${REPO_NAME}:${IMAGE_TAG} ${AWS_ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com/${REPO_NAME}:${IMAGE_TAG}
docker push ${AWS_ACCOUNT_ID}.dkr.ecr.${REGION}.amazonaws.com/${REPO_NAME}:${IMAGE_TAG}
