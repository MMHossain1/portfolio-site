# Production-Hosted Flask Portfolio Platform

A modular, containerised personal portfolio application built with **Python and Flask**, developed during the Meta–MLH Production Engineering Fellowship. Beyond application development, I implemented its deployment infrastructure, reverse-proxy configuration, monitoring and operational management on a cloud-hosted Linux server.

## Overview

The project combines backend development with practical production engineering, covering application architecture, containerisation, database integration, deployment automation, infrastructure monitoring and server administration.

## Technical Stack

| Category | Technologies |
|---|---|
| Backend | Python, Flask, Jinja2 |
| Database | MariaDB, Peewee ORM, PyMySQL |
| Infrastructure | Linux, DigitalOcean Droplets, Docker, Docker Compose |
| Networking | Nginx, Reverse Proxy, HTTPS, Request Rate Limiting |
| Monitoring | Prometheus, Grafana |
| Testing | Python unittest |
| Automation | CI/CD, Shell Scripting, GitHub Actions |
| Frontend | HTML, CSS, JavaScript, Leaflet |

## Engineering Contributions

This repository was forked from a group project. My group partner contributed the HTML for her portfolio section; I completed the rest of the work described below.

### 1. Backend Development
- Developed a modular Flask application using reusable Jinja2 templates, application routing and dynamic content rendering.
- Implemented data-driven portfolio sections covering professional experience, education, hobbies and geographical locations.
- Structured application components to support maintainability and extensibility.

### 2. Containerisation & Deployment
- Containerised the application using Docker and orchestrated application and database services using Docker Compose.
- Provisioned and deployed the application on a DigitalOcean Linux Droplet.
- Configured a MariaDB database with persistent Docker volumes.
- Established remote server administration through SSH, managing deployments, application processes and infrastructure maintenance.

### 3. Reverse Proxy & Network Infrastructure
- Configured Nginx as a reverse proxy to route external HTTP/HTTPS traffic to the Flask application.
- Implemented request rate limiting to control incoming traffic and mitigate excessive request activity.
- Configured HTTPS and automated certificate management using Certbot-backed Nginx infrastructure.

### 4. Monitoring & Production Operations
- Integrated Prometheus and Grafana to monitor infrastructure and container performance, providing system visibility through metrics and dashboards.
- Used Linux diagnostic utilities, including `top` and `htop`, to investigate CPU utilisation, memory consumption and abnormal process behaviour.
- Performed process-level troubleshooting by identifying process IDs, investigating resource-intensive processes and managing process termination.
- Used SSH for remote debugging, deployment management and server maintenance.

### 5. Testing & Automation
- Implemented automated application tests using Python's `unittest` framework.
- Developed shell scripts to simplify test execution and deployment workflows.
- Integrated automated testing and CI/CD workflows to improve deployment consistency and software reliability.

## Architecture

The production deployment uses a containerised, multi-service architecture:

```text
                  External Traffic
                         |
                         v
                Nginx Reverse Proxy
                 /             \
          HTTPS /               \ Rate Limiting
               |
               v
          Flask Application
           (Docker)
               |
               v
          MariaDB Database
           (Docker)
               |
          Persistent Volume


       Infrastructure Monitoring
               |
        Prometheus Metrics
               |
               v
          Grafana Dashboards
```

## Project Structure

```text
portfolio-site/
├── .github/
│   └── workflows/       # CI/CD workflows
├── app/
│   ├── __init__.py      # Flask application and routes
│   ├── data.py          # Portfolio content
│   ├── static/          # CSS, images and assets
│   └── templates/       # Jinja2 templates
├── tests/               # Automated unit tests
├── user_conf.d/         # Nginx configuration
├── Dockerfile
├── docker-compose.yml
├── docker-compose.prod.yml
├── requirements.txt
├── run_test.sh
├── redeploy-site.sh
└── example.env
```

## Running Locally

### Prerequisites
- Python 3
- Docker and Docker Compose
- Git

### Installation

```bash
git clone https://github.com/MMHossain1/portfolio-site.git
cd portfolio-site
```

Configure environment variables using the provided template:

```bash
cp example.env .env
```

Install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the application:

```bash
flask --app app run
```

Alternatively, launch the containerised development environment:

```bash
docker compose up --build
```

### Running Tests

```bash
./run_test.sh
```

## Engineering Focus

This project provided practical experience in:

- Designing maintainable Python backend applications.
- Containerising and deploying multi-service applications.
- Configuring reverse proxies and network-level traffic controls.
- Monitoring infrastructure and investigating resource utilisation.
- Diagnosing Linux process and server-level issues.
- Automating testing and deployment workflows.
- Managing application and database services in a cloud environment.

## Repository

[GitHub – Portfolio Site](https://github.com/MMHossain1/portfolio-site)

**Author:** Mohammed Mohiuddin Hossain

*Developed and maintained as part of the Meta–MLH Production Engineering Fellowship.*