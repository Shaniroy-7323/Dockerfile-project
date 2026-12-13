FROM python:3.12-slim
WORKDIR /app.py
COPY requirments.txt .
RUN pip install --no-cache-dir -r requirments.txt
COPY . .
EXPOSE 5000
CMD ["python","app.py"]
