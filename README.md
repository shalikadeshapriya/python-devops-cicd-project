# Python DevOps CI/CD Project

## 1. Project Overview

This project demonstrates how to build a Python Flask application and automate its testing and Docker image building using GitHub Actions.

The project introduces essential DevOps practices, including version control, automated testing, containerization, and Continuous Integration (CI).

## 2. Technologies Used

- **Python** – Application development
- **Flask** – REST API development
- **Pytest** – Automated testing
- **Git** – Version control
- **GitHub** – Source code hosting
- **Docker** – Application containerization
- **GitHub Actions** – CI/CD automation

## 3. Project Features

- Flask API with home and health-check endpoints
- Automated application tests using Pytest
- Docker image creation
- GitHub repository integration
- Automated CI pipeline using GitHub Actions
- Pipeline failure detection and recovery

## 4. Project Structure

```text
python-devops-cicd-project/
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── tests/
│   └── test_app.py
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## 5. Run the Application Locally

### Step 1: Clone the repository

```bash
git clone https://github.com/shalikadeshapriya/python-devops-cicd-project.git
```

### Step 2: Navigate to the project folder

```bash
cd python-devops-cicd-project
```

### Step 3: Create a virtual environment

```bash
py -m venv venv
```

### Step 4: Activate the virtual environment (Windows PowerShell)

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 6: Run automated tests

```bash
python -m pytest -v
```

### Step 7: Start the Flask application

```bash
python app.py
```

Open the following URLs in your browser:

- Home endpoint: http://127.0.0.1:5000/
- Health endpoint: http://127.0.0.1:5000/health

The health endpoint should return:

```json
{
  "status": "UP"
}
```

## 6. Build and Run with Docker

### Build the Docker image

```bash
docker build -t python-devops-app:1.0 .
```

### Run the Docker container

```bash
docker run -d -p 5000:5000 --name devops-demo python-devops-app:1.0
```

### Verify the running container

```bash
docker ps
```

Open http://localhost:5000/health to verify the application.

### Stop and remove the container

```bash
docker stop devops-demo
docker rm devops-demo
```

If port 5000 is already occupied, use `-p 5001:5000` and open http://localhost:5001/health instead.

## 7. CI/CD Pipeline Using GitHub Actions

The project uses GitHub Actions to automate testing and Docker image building.

The workflow is triggered when:

- Code is pushed to the `main` branch.
- A pull request targets the `main` branch.
- The workflow is manually triggered.

### Pipeline Stages

1. **Checkout source code** – Downloads the repository to the GitHub runner.
2. **Set up Python** – Configures Python 3.11.
3. **Install dependencies** – Installs the required Python packages.
4. **Execute automated tests** – Runs Pytest test cases.
5. **Set up Docker Buildx** – Prepares the Docker build environment.
6. **Build Docker image** – Builds the Docker image.

The Docker image is built for verification but is not published to Docker Hub or another container registry.

## 8. Pipeline Failure Handling

A failure-handling exercise was performed to verify the reliability of the CI pipeline.

- Temporarily changed the expected health status from `UP` to `DOWN`.
- Executed the tests and observed one passing test and one failing test.
- Pushed the intentionally incorrect test to GitHub.
- Verified that GitHub Actions detected the failure.
- Confirmed that the subsequent Docker build steps were skipped.
- Restored the correct assertion and pushed the changes again.
- Verified that the pipeline succeeded.

This demonstrates how automated testing helps prevent an unsuccessful build from progressing through the pipeline.

## 9. Author

**Shalika Deshapriya**

GitHub: https://github.com/shalikadeshapriya

---

## 10. Project Screenshots

### Flask Application

**Home API Response**

![Home API](screenshots/flask-home-api.png)

**Health API Response**

![Health API](screenshots/flask-health-api.png)

### Automated Testing

![Pytest Results](screenshots/pytest-results.png)

### Docker Containerization

**Docker Image**

![Docker Image](screenshots/docker-image.png)

**Running Docker Container**

![Docker Container](screenshots/docker-container.png)

### GitHub Actions CI/CD Pipeline

**Successful Pipeline**

![Pipeline Success](screenshots/pipeline-success.png)

**Failed Pipeline – Failure Handling**

![Pipeline Failure](screenshots/pipeline-failure.png)

**Restored Successful Pipeline**

![Pipeline Restored](screenshots/pipeline-restored.png)

**Complete Workflow History**

![GitHub Actions History](screenshots/github-actions-history.png)
