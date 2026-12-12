
# Use Python 3.12 as the base image
FROM python:3.12-slim

# Set working directory inside container
WORKDIR /app

# Copy dependency file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ .

# Cloud Run application port
ENV PORT=8080

EXPOSE 8080

# Start Python HTTP application
CMD ["functions-framework", "--target=hello_http", "--host=0.0.0.0", "--port=8080"]
