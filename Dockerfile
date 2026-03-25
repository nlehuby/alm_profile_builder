FROM python:3.14-trixie

ENV PYTHONDONTWRITEBYTECODE 1

WORKDIR /opt/app/

COPY main.py .
