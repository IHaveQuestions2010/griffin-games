FROM python:3.15-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends git && rm -rf /var/lib/apt/lists/*

RUN --mount=type=cache,target=/root/.cache/pip \
    --mount=type=bind,source=web/requirements.txt,target=tmp/requirements.txt \
    python -m pip install -r tmp/requirements.txt gunicorn

ENV AM_I_A_DOCKER_CONTIANER=Yes

COPY web /app/app

CMD ["gunicorn", "app.wsgi:app", "--bind", "0.0.0.0:6769"]