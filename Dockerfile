FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt ./
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
COPY myfirstsite  ./
CMD ["gunicorn", "myfirstsite.wsgi:application", "--bind", "0.0.0.0:8000"]