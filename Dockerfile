FROM python:3.11

WORKDIR /app

# Copy everything from project root
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run Gunicorn with project’s WSGI
CMD ["gunicorn", "health_management.wsgi:application", "--bind", "0.0.0.0:8000"]