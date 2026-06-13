FROM python:3.12-slim

WORKDIR /app

COPY . .

RUN pip install psutil

CMD ["python", "dashboard.py"]