
# Use Python as the base image
FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Copy the requirements file
COPY requirements.txt .

# Install required packages
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Make port 5000 available
EXPOSE 5000

# Start the Flask application
CMD ["python", "app.py"]
