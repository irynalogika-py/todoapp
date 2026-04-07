FROM python:3.12-slim

WORKDIR /app

COPY todoapp.py .

CMD ["python", "TO-DO-APP.py"]
