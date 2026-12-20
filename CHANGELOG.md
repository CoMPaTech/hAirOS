# hAirOS Custom Component Changelog

## Changelog

### DEC 2026 [2.3.0a2]

- Uses `airos` 0.8.1: devices are detected through their public identification, so a Wave no longer gets a failed airOS login and the `Request to .../api/auth failed with status 401` error at setup is gone ([python-airos#302](https://github.com/CoMPaTech/python-airos/issues/302))
- The client class (airOS 6, airOS 8, GigaBeam or Wave) is now picked by the library (`get_device_class`)
- New "Let the device check for new firmware" setting in the additional settings (off by default, change it with Reconfigure). Currently only used for Wave devices (airOS 8 devices always check): when on, Home Assistant asks the device once a day, the device asks Ubiquiti, and a firmware update entity shows the result (it cannot install firmware on Wave). Home Assistant itself does not contact Ubiquiti
- Wave and GigaBeam: "Running on backup link" binary sensor, on when traffic runs over the 5 GHz backup radio
- Wave: 5 GHz remote signal sensor (disabled by default)
- Firmware update entity: follows the firmware check (so the daily check is scheduled) and is unavailable while the check fails

### DEC 2026 [2.3.0a1]

- Resync with the Home Assistant core `airos` integration (core `dev`)
- Uses `airos` 0.8.0 from PyPI instead of a git commit
- Test build for Ubiquiti Wave support (Wave Nano, point-to-point, [python-airos#299](https://github.com/CoMPaTech/python-airos/issues/299)): detected through the firmware family, uses the `AirOSWave` class
- Wave: the GigaBeam 60 GHz and 5 GHz radio sensors and link binary sensors, throughput and 60 GHz link scores, plus (disabled by default) temperature, 60 GHz remote signal and radiated power
- Wave: no reboot button and no firmware update entity yet, the library does not support these on Wave

### DEC 2026 [2.2.0a3]

- GigaBeam: the 60 GHz radio is the main link, so wireless frequency and capacity now always show the 60 GHz radio (capacity unknown while it is down) ([python-airos#291](https://github.com/CoMPaTech/python-airos/issues/291))
- GigaBeam: added 60 GHz and 5 GHz link (connectivity) binary sensors, active band, per radio signal, link uptime, connected time and availability, 5 GHz frequency and capacity, overall link availability and time since NTP sync (diagnostic)

### DEC 2026 [2.2.0a2]

- GigaBeam: link capacity sensors now show the 60 GHz link when it is active instead of the 5 GHz backup radio ([python-airos#291](https://github.com/CoMPaTech/python-airos/issues/291))

### NOV 2026 [2.2.0a1]

- Resync with the Home Assistant core `airos` integration (core `dev`, compatible with 2026.11)
- Test build for airMAX GigaBeam support ([python-airos#291](https://github.com/CoMPaTech/python-airos/issues/291)): uses the `AirOSGigaBeam` class when the device reports a GigaBeam model, with `airos` installed from the latest `feat/gigabeam` commit of python-airos

### JUL 2025 [0.1.0]

- Functional device reconnect and align with potential Core PR

### JUL 2025 [0.0.8] and [0.0.9]

- Introducing more and better exceptions

### JUL 2025 [0.0.7]

- Update module to 0.0.7 - adding testing and 'visit device' link

### JUL 2025 [0.0.4]

- Split module

### JUL 2025 [0.0.2]

- Improve handling and visualisation

### JUL 2025 [0.0.1]

- Initial release (for point-to-point connection)
