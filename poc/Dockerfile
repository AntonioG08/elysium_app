# 1. Base image
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy only the dependencies first (Docker cache optimization)
COPY requirements.txt .

# 4. Install the dependencies 
RUN pip install --no-cache-dir -r requirements.txt 

# 5. Copy the actual script and test code 
COPY . . 

# 6. Default command to run
CMD ["python", "vitals_reporter.py"]
