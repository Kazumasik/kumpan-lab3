FROM python:3.12-slim
WORKDIR /Kumpan
COPY . /Kumpan
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
CMD ["python", "gtrans3.py"]
