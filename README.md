# MineCare AI Backend

This is the backend API for MineCare AI, a predictive maintenance app for the mining industry.

## Features

- Predict equipment failure using sensor data
- FastAPI-based REST API
- Dockerized for easy deployment

## How to Run with Docker

1. Clone or download this repository.

2. Open a terminal in the project directory.

3. Build the Docker image:
   docker build -t minecare-ai .

4. Run the Docker container:
   docker run -p 8000:8000 minecare-ai

5. Access the API at:
   http://localhost:8000

6. Use Swagger UI to test endpoints:
   http://localhost:8000/docs
