FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1
WORKDIR /app
RUN pip install --upgrade pip
RUN pip install "poetry==2.2.1"
RUN poetry config virtualenvs.create false --local
COPY pyproject.toml poetry.lock ./
RUN poetry install  --no-root
COPY myfirstsite  ./
RUN python ./myfirstsite/manage.py collectstatic
CMD ["gunicorn", "myfirstsite.wsgi:application", "--bind", "0.0.0.0:8000"]