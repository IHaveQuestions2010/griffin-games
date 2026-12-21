FROM ghcr.io/astral-sh/uv:python3.15-trixie-slim

RUN groupadd --system --gid 999 webapp \
    && useradd --system --gid 999 --uid 999 --no-create-home \
        --home-dir /nonexistent --shell /usr/sbin/nologin webapp

WORKDIR /app

COPY web/pyproject.toml web/uv.lock ./
RUN uv sync --frozen \
    && uv pip install --python /app/.venv/bin/python gunicorn

COPY web/ /app/web/
RUN mkdir -p /app/web/flask_session \
    && chown webapp:webapp /app/web/flask_session

ENV AM_I_A_DOCKER_CONTIANER=Yes \
    HOME=/nonexistent

USER webapp

CMD ["/app/.venv/bin/gunicorn", "web.wsgi:app", "--bind", "0.0.0.0:6769"]
