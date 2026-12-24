# alienware-lights

Turns off the lights on an Alienware 15 R4 running Linux. Needs only Python 3 and systemd.

## Install

```
sudo ./install.sh
```

Turns the lights off now and at every boot.

## Use

```
sudo lights off
sudo lights on
```

## Uninstall

```
sudo ./uninstall.sh
```

## Test

```
python3 -m unittest
```

## Other models

Only tested on the 15 R4 (USB ID `187c:0550`, shown by `lsusb`). Other models may need different `ZONES` in `lights.py`.

Protocol details came from [alien-lights](https://github.com/JakeLaney/alien-lights) and [OpenRGB](https://gitlab.com/CalcProgrammer1/OpenRGB).
