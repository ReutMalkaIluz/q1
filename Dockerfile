FROM python:3.14.4

WORKDIR /app

COPY requirements.txt .

RUN mkdir -p /app/logs
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "q1.py"]
