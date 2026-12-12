FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir pdm
COPY pyproject.toml pdm.lock README.md ./
COPY src ./src
RUN pdm install --prod --no-lock --no-editable
ENV PYTHONPATH=/app/src
CMD ["pdm", "run", "python", "-m", "user_backend"]
