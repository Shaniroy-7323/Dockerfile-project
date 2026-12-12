FROM python3.12-slim

WORKDIR /app

COPY requirments.txt .

RUN pip install --no-chache-dir requirments.txt

COPY . .

EXPOSE 5000

CMD ["python","app.py"]
