#!/bin/bash
set -e

spinner() {
  local pid=$1
  local delay=0.1
  local spinstr='|/-\'

  while kill -0 "$pid" 2>/dev/null; do
    local temp=${spinstr#?}
    printf " [%c]  " "$spinstr"
    spinstr=$temp${spinstr%"$temp"}
    sleep $delay
    printf "\b\b\b\b\b\b"
  done

  printf "      \b\b\b\b\b\b"
}

echo "Building the Docker Image, please wait..."
docker build -t python-env . > /dev/null 2>&1 &
BUILD_PID=$!
spinner $BUILD_PID
wait $BUILD_PID

echo "Running the container..."
docker run -it --rm python-env

echo "Cleaning up..."
docker rmi python-env 2>/dev/null || true
