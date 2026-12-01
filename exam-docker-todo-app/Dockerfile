FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py index.html ./
RUN mkdir -p /app/data

ENV PORT=3000
ENV DATA_DIR=/app/data
EXPOSE 3000

CMD ["python", "app.py"]
