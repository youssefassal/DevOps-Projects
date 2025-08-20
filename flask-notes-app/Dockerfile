# Use lightweight Python base image
FROM python:3.11-slim

# Set workdir
WORKDIR /app

# Copy requirements first (to leverage Docker cache)
COPY app/requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the app code
COPY app/ .

# Expose the app port
EXPOSE 5000

# Run with gunicorn (for production readiness)
CMD ["gunicorn", "-b", "0.0.0.0:5000", "main:app"]
