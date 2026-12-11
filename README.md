# DevOps Portfolio

Author: Shiva Krishna

All data is synthetic or invented sample data. Run commands from each project folder.

| Project | Shows | Run |
|---|---|---|
| 1-capacity-api-cicd | API, tests, Docker, GitHub Actions | `docker build -t capacity . && docker run -p 8000:8000 capacity` |
| 2-server-monitoring | Prometheus metrics and alerts, Grafana, Compose | `docker compose up --build` |
| 3-doc-search-k8s | Kubernetes deployment, probes, resource limits | see below |

Project 3 (needs kind and kubectl):

    kind create cluster
    docker build -t doc-search:local .
    kind load docker-image doc-search:local
    kubectl apply -f k8s/app.yaml
    kubectl port-forward svc/doc-search 8000:80

Grafana (project 2): open localhost:3000 and add the data source http://prometheus:9090.
