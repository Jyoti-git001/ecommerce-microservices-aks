# E-Commerce Platform — Microservices CI/CD & AKS Deployment

This project containerizes an e-commerce platform into microservices using Docker and deploys them on Azure Kubernetes Service (AKS) with an automated CI/CD pipeline on Azure DevOps.

## What This Project Does

Instead of building one big application, I split it into 4 separate microservices. Each service runs in its own Docker container and is deployed independently on AKS.

## Tech Stack

| Tool | Purpose |
|---|---|
| Azure DevOps | CI/CD pipeline to build and deploy automatically |
| Docker | Containerize each microservice |
| Docker Compose | Run all services locally for testing |
| Kubernetes (AKS) | Deploy and manage containers on Azure |
| Azure Container Registry | Store my Docker images |
| Git | Version control with commit SHA image tagging |
| Python Flask | Backend code for all services |

## Microservices

| Service | Port | What it does |
|---|---|---|
| user-service | 5001 | Manages user accounts |
| product-service | 5002 | Shows list of products |
| order-service | 5003 | Handles orders |
| payment-service | 5004 | Processes payments |

## Key Features

- 4 independent microservices each in their own container
- Git commit SHA used as image tag for full traceability
- Rolling updates — zero downtime during deployments
- Kubernetes liveness and readiness probes — auto restarts if service crashes
- Horizontal Pod Autoscaler — scales up when CPU is high
- Docker Compose for easy local testing

## Pipeline Stages

1. Build — builds Docker image for all 4 services and pushes to ACR
2. Test — runs pytest on all services
3. Deploy — deploys all services to AKS with rolling update

## Author

Sushree Jyotirmayee Mallick
- LinkedIn: https://linkedin.com/in/sushreejyotirmayee
- GitHub: https://github.com/Jyoti-git001
