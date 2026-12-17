FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir 'Django>=5.2,<5.3' 'psycopg[binary]>=3.2,<4' requests gunicorn
COPY . .
CMD ["gunicorn","--bind","0.0.0.0:8000","--access-logfile","-","wsgi:application"]
