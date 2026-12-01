# Add-on Impressora D400 — Home Assistant V1.0
ARG BUILD_FROM=ghcr.io/home-assistant/aarch64-base:3.22
FROM ${BUILD_FROM}

# python3 + Pillow (imagem), aiohttp (API), poppler-utils (pdftoppm/pdfinfo),
# bluez (bluetoothctl, só o cliente: o bluetoothd é o do HA OS, via D-Bus)
RUN apk add --no-cache python3 py3-pip py3-pillow py3-aiohttp poppler-utils bluez \
 && pip install --no-cache-dir --break-system-packages \
        --extra-index-url https://wheels.home-assistant.io/musllinux-index/ \
        "bleak==3.1.0"

COPY app/ /app/
WORKDIR /app
CMD ["python3", "-u", "/app/servidor.py"]
