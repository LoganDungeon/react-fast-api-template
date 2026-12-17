# Use the official Python base image
FROM python:3.14-slim

# Set the working directory in the container
WORKDIR /app_container

# Copy the requirements file to the container
COPY requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir --upgrade -r requirements.txt

# Copy the application code to the container
COPY . /app_container

# Add a script to check if the SQLite file exists
RUN chmod +x /app_container/app/check_db.sh

# Set environment variables for the database
ENV DB_FILE_PATH="/app_container/app/data/dummy.db"
ENV DB_FOLDER_PATH="/app_container/app/data/"
ENV DB_INIT_FILE="/app_container/app/data_init/dummy.db.local"

# Expose the port on which the FastAPI application will run
EXPOSE 18080

# check the database and start the FastAPI application
CMD ["/bin/sh", "-c", "/app_container/app/check_db.sh && uvicorn app.src.main:app --host 0.0.0.0 --port 18080"]
