#!/bin/bash
set -e

# DOCKER IMAGE BUILD
echo "Building the Docker image, please wait..."
docker build -t python-piscine . > /dev/null 2>&1

# DOCKER RUN
echo "Container is running."
docker run --rm -it python-piscine
