
# Python Cloud Run Application

## Project Description
A Python HTTP application deployed to Google Cloud Run using Harness CI/CD.

## Technologies
- Python 3.12
- Pytest
- Docker
- GitHub
- Harness CI/CD
- Google Artifact Registry
- Google Cloud Run

## CI Pipeline
1. Checkout source code from GitHub.
2. Install Python dependencies.
3. Run unit tests.
4. Build Docker image.
5. Push image to Google Artifact Registry.

## CD Pipeline
1. Deploy to DEV.
2. Deploy to QA.
3. UAT approval and deployment.
4. PROD approval and deployment.

## Application Endpoint
The application accepts an optional name parameter.

Example:
`/?name=Harness`