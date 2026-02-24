FROM python:3.10-slim-bookworm

RUN	pip install poetry && \
	poetry config virtualenvs.in-project true

WORKDIR /app

COPY . .

RUN	poetry install \
	--no-interaction \
	--no-ansi \
	--with ex00,ex01,ex02,ex03,ex04,ex05

CMD ["/bin/bash"]
