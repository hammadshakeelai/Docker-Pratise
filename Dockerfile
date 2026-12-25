FROM python:3.12-slim
WORKDIR /app
COPY worker.py coordinator.py ./
CMD ["python","worker.py"]