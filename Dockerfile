FROM mcr.microsoft.com/devcontainers/python:3-bullseye

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -y --no-install-recommends \
    mininet \
    openvswitch-switch \
    net-tools \
    iproute2 \
    iputils-ping \
    x11-apps \
    xauth \
    bridge-utils \
    && apt-get clean -y && rm -rf /var/lib/apt/lists/*


ENV DEBIAN_FRONTEND=dialog