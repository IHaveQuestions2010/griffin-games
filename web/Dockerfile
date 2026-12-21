FROM ghcr.io/astral-sh/uv:python3.15-trixie-slim

WORKDIR /app

COPY web/pyproject.toml web/uv.lock ./
RUN uv sync --frozen \
    && uv pip install --python /app/.venv/bin/python gunicorn

COPY web/ /app/web/

ENV AM_I_A_DOCKER_CONTIANER=Yes

CMD ["uv", "run", "gunicorn", "web.wsgi:app", "--bind", "0.0.0.0:6769"]
