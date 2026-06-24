FROM python:3.11-slim@sha256:563c216740fec2091c99b62bea4ba35cd550c31e644510120504d0be3d0eee80

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
