# Use lightweight official Python image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy project files
COPY custom_csv.py benchmark.py README.md requirements.txt ./

# Install dependencies (none external, but future-proof)
RUN pip install --no-cache-dir -r requirements.txt

# Default command to run benchmark
CMD ["python", "benchmark.py"]
