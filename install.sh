#!/bin/sh
# Install the lights command and turn the lights off now and at every boot.
# Usage: sudo ./install.sh
set -eu
cd "$(dirname "$0")"

install -m 755 lights.py /usr/local/sbin/lights
install -m 644 lights-off.service /etc/systemd/system/lights-off.service
systemctl daemon-reload
systemctl enable lights-off.service
systemctl restart lights-off.service
echo "Installed. Lights are off now and will be turned off at every boot."
