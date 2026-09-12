FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy dependencies first for better cache utilization
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Set volume for persistent output files
VOLUME ["/app/output"]

# Default command to run the interactive CLI
# Use -it when running the docker container to interact with the menu
CMD ["python", "app.py"]
