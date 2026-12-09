# hAirOS Custom Component Changelog

## Changelog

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
