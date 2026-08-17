# MicroServices Application Deployment on Minikube using Helm

A containerized **Food Delivery Microservices Application** built with Django and Django REST Framework and deployed to Kubernetes using Helm.

## Overview
The project was developed to practice **microservices architecture, containerization, Infrastructure as Code (IaC), container registries, Kubernetes, and Helm-based deployments.

Each microservice is independently containerized and has its own Amazon Elastic Container Registry (ECR) repository provisioned using Terraform. The application is deployed to a local Kubernetes cluster running on Minikube using a Helm chart.

## Architecture
The application is divided into the following microservices:
- Restaurant Service - Manages restaurants and restaurant information.
- Menu Service - Manges menus and menu items.
- Order Service - Handles customer orders.
- Payment Service - Handles payment-related operations.
- Delivery Service - Manages delivery information and delivery status.
- Notification Service - Handles application notifications.


## Technologies Used
- Python (Django and Django REST Framework)
- Docker
- AWS
- Terraform
- Amazon ECR
- Kubernetes
- Minikube
- Helm and Helm Charts
- kubectl
- Git/GitHub

## Prerequisites
Before running the project, install the following:
- Git
- Docker 
- AWS CLI
- Terraform
- Minikube
- kubectl
- Helm

Verify the installations:
```
git --version
docker --version
aws --version
terraform --version
minikube version
kubectl version --client
helm version
```

## Project Structure
The project contains the individual microservices, Terraform configuration, and Helm chart.

```
.
├── food-delivery-app
│   ├── restaurant-service/
│   ├── menu-service/
│   ├── order-service/
│   ├── payment-service/
│   ├── delivery-service/
│   ├── notification-service/
│   └── docker-compose.yml
│
├── food-delivery-app-chart
│   ├── Chart.yaml
│   ├── values.yaml
│   ├── .helmignore
│   └── templates/
│       ├── _helpers.tpl
│       ├── deployment.yaml
│       └── service.yaml
│
├── Infrastructure
│   ├── backend.tf
│   ├── ecr.tf
│   ├── locals.tf
│   ├── output.tf
│   └── provider.tf
│
└── README.md
```

## Set Up
### Step 1: AWS Configuration
Configure AWS credentials on machine:
```bash
aws configure
```
Verify credentials are working:
```bash
aws sts get-caller-identity
```
The AWS identity being used must have required permission to create and manage the ECR repositories used by the project.

### Step 2: Clone the Repository
Clone the repository:
```bash
git clone https://github.com/Adeife79/microservices-application-deployment-with-helm.git
```

Navigate into the project folder

### Step 3: Provision ECR Repository with Terraform
Navigate to the Infrastructure directory:
```bash
cd Infrastructure
```
Initialize Terraform:
```bash
terraform init
```
Review the infrastructure that Terraform will create:
```bash
terraform plan
```
Apply the configuration:
```bash
terraform apply -auto-approve
```
Verify the repositories provisioned:
```bash
aws ecr describe-repositories
```

### Step 4: Authenticate Docker with Amazon ECR
Authenticate Docker to your AWS ECR registry.
```bash
aws ecr get-login-password --region <AWS_REGION> | docker login --username AWS --password-stdin <AWS_ACCOUNT_ID>.dkr.ecr.<AWS_REGION>.amazonaws.com
```
A successful authentication will return:
```
Login Succeeded
```

### Step 5: Build Docker Images
Navigate to the food-delivery-app directory
```bash
cd food-delivery-app
```

Build an image for each microservice.
```bash
docker build -t <IMAGE_NAME>:<tagname> 
```
Repeat this for the other microservices.

### Step 6: Tag the Images for ECR
Each Docker image needs to be tagged with its corresponding ECR repository:
```bash
docker tag <IMAGE_NAME>:<tagname> <AWS_ACCOUNT_ID>.dkr.ecr.<AWS_REGION>.amazonaws.com/<IMAGE_NAME>:<tagname>
```
Repeat this for the other microservices.

### Step 7: Push Images to ECR
Push each image to its corresponding ECR repository:
```bash
docker push <AWS_ACCOUNT_ID>.dkr.ecr.<AWS_REGION>.amazonaws.com/<IMAGE_NAME>:<tagname>
```
Repeat for the other repositories as required.

### Step 8: Start Minikube
Start the local Kubernetes cluster:
```bash
minikube start
```
Check the cluster status:
```bash
minikube status
```
Verify the node:
```bash
kubectl get nodes
```

### Step 9: Configure ECR Access for Minikube
Kubernetes pods need to pull private images from ECR, so Minikube needs permission to authenticate to the ECR registry.
Obtain an ECR login password first:
```bash
aws ecr get-login-password --region <AWS_REGION>
```
Then create the Kubernetes secret:
```bash
kubectl create secret docker-registry <SECRET_NAME> --docker-server=<AWS_ACCOUNT_ID>.dkr.ecr.<AWS_REGION>.amazonaws.com --docker-username=AWS --docker-password="$(aws ecr get-login-password --region <AWS_REGION>)
```

### Step 10: Validate the Helm Chart and Deploy the Application with Helm
Navigate to the food-delivery-app-chart:
```bash
cd food-delivery-app-chart
```

Validate the chart:
```bash
helm lint .
```

Install the Helm chart:
```bash
helm install food-delivery-app .
```

Check Helm release:
```bash
helm list
```
You will see:
```
    NAME            STATUS 
food-delivery      deployed
```

### Step 11: Verify the Kubernetes Deployment
Check all resources:
```bash
kubectl get all
```

### Step 12: Run Django Migrations
After the services are deployed, apply Django migrations to the appropriate services.
First identify the pods:
```bash
kubectl get pods
```

Then run:
```bash
kubectl exec -it <pod-name> -- /bin/bash
```
Inside the pod, run:
```bash
python manage.py migrate
python manage.py createsuperuser
```
Repeat the migration process for other services, since each service has its own Django database models.

### Step 13: Access the Services
Since the servcies are exposed through a Minikube-accessible service type, use:
```bash
miniube service <service-name> --url
```
Minikube will return a URL such as:
```
http://127.0.0.1:<PORT>
```
Use the generated URL to access the service through a browser.

## Contributions
Contributions and suggestions are welcome.

