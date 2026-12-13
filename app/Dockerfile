FROM python:3.15-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*

RUN --mount=type=cache,target=/root/.cache/pip \
    --mount=type=bind,source=app/requirements.txt,target=tmp/requirements.txt \
    python -m pip install -r tmp/requirements.txt gunicorn

COPY app /app/app

CMD ["gunicorn", "app.wsgi:app", "--bind", "0.0.0.0:6769"]