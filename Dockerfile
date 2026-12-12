FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN --mount=type=secret,id=certs,target=/tmp/trust.pem if [ -f /tmp/trust.pem ]; then export PIP_CERT=/tmp/trust.pem; fi; pip install --no-cache-dir -r requirements.txt
COPY . .
ENV OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
CMD ["python","run.py"]
