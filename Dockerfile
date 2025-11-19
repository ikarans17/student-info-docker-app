# 1. Use official Python image as base
FROM python:3.11-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy requirement file and install deps
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy rest of the project files
COPY . /app

# 5. Expose Flask port
EXPOSE 5000

# 6. Command to run the app
CMD ["python", "app.py"]
