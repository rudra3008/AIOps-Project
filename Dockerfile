# Use an official lightweight Python image as the base
FROM python:3.9-slim

# Set the working directory inside the container to /app
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code into the container
COPY . .

# Expose port 5000 to allow traffic to the container
EXPOSE 5000

# The command to run when the container starts
CMD ["flask", "run", "--host=0.0.0.0"]