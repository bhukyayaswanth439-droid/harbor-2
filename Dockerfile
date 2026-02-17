FROM python:3.11-slim

WORKDIR /app

# Install necessary tools
RUN apt-get update && apt-get install -y \
    jq \
    && rm -rf /var/lib/apt/lists/*

# Copy input data
COPY environment/input.json /app/input.json

# Create output directory
RUN mkdir -p /app

CMD ["/bin/bash"]
