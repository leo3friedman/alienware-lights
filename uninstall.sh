#!/bin/sh
# Remove the lights command and boot service. Leaves the lights as they are.
# Usage: sudo ./uninstall.sh
set -eu

if [ -e /etc/systemd/system/lights-off.service ]; then
    systemctl disable lights-off.service
fi
rm -f /etc/systemd/system/lights-off.service /usr/local/sbin/lights
systemctl daemon-reload
echo "Uninstalled."
