#!/bin/bash
# Fetchly Backend Automated Linux VPS Deployment Script
# Tested on Ubuntu 22.04 LTS / Oracle Cloud ARM VM

set -e

echo "=== Fetchly Backend Deployment Started ==="

# 1. Update System & Install Core Dependencies
sudo apt update && sudo apt upgrade -y
sudo apt install -y python3-pip python3-venv ffmpeg nginx certbot python3-certbot-nginx git

# 2. Setup Project Directory
APP_DIR="/var/www/fetchly-backend"
sudo mkdir -p $APP_DIR
sudo chown -R $USER:$USER $APP_DIR

# 3. Create Python Virtualenv & Install Packages
python3 -m venv $APP_DIR/venv
$APP_DIR/venv/bin/pip install --upgrade pip
$APP_DIR/venv/bin/pip install -r requirements.txt
$APP_DIR/venv/bin/pip install uvicorn gunicorn

# 4. Setup Systemd Service
cat <<EOF | sudo tee /etc/systemd/system/fetchly.service
[Unit]
Description=Fetchly FastAPI Video Downloader Backend
After=network.target

[Service]
User=$USER
WorkingDirectory=$APP_DIR
ExecStart=$APP_DIR/venv/bin/gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 127.0.0.1:8000
Restart=always

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable fetchly
sudo systemctl restart fetchly

echo "=== Fetchly Backend Service Started Successfully! ==="
