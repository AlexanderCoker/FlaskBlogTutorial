FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Environment vars
ENV FLASK_APP=run.py

# Expose port
EXPOSE 5000

# Use Gunicorn with Flask factory
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "run:app"]
