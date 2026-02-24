FROM python:3.10-slim-bookworm

WORKDIR /home

COPY . .

RUN python3 -m pip install tqdm

WORKDIR /home/ex09

RUN	mv tester.py /usr/local/bin/package_tester.py

RUN	python3 -m pip install -U pip && \
	python3 -m pip install build && \
	python3 -m build

WORKDIR /home

CMD ["bash"]
