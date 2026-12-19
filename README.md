# Ubiquiti airOS Custom Component for Home Assistant

**:warning::warning::warning:Read the [release notes](https://github.com/CoMPaTech/hAirOS/releases) before upgrading, in case there are BREAKING changes! :warning: :warning: :warning:**

[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/CoMPaTech/hAirOS/)
[![CodeFactor](https://www.codefactor.io/repository/github/CoMPaTech/hAirOS/badge)](https://www.codefactor.io/repository/github/CoMPaTech/hAirOS)
[![HASSfest](https://github.com/CoMPaTech/hAirOS/workflows/Validate%20with%20hassfest/badge.svg)](https://github.com/CoMPaTech/hAirOS/actions)
[![Generic badge](https://img.shields.io/github/v/release/CoMPaTech/hAirOS)](https://github.com/CoMPaTech/hAirOS)

[![CodeRabbit.ai is Awesome](https://img.shields.io/badge/AI-orange?label=CodeRabbit&color=orange&link=https%3A%2F%2Fcoderabbit.ai)](https://coderabbit.ai)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=CoMPaTech_hAirOS&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=CoMPaTech_hAirOS)
[![Technical Debt](https://sonarcloud.io/api/project_badges/measure?project=CoMPaTech_hAirOS&metric=sqale_index)](https://sonarcloud.io/summary/new_code?id=CoMPaTech_hAirOS)
[![Code Smells](https://sonarcloud.io/api/project_badges/measure?project=CoMPaTech_hAirOS&metric=code_smells)](https://sonarcloud.io/summary/new_code?id=CoMPaTech_hAirOS)

## Testing Wave support

This version is the Home Assistant core `airos` integration plus test support for Ubiquiti Wave devices such as the Wave Nano ([python-airos#299](https://github.com/CoMPaTech/python-airos/issues/299)). GigaBeam support is already part of Home Assistant core. Installing this replaces the core `airos` integration until you remove it again. Please share a debug log (`airos` and `custom_components.airos`) in the issue.

For Wave devices this version adds:

- A firmware update entity that shows when new firmware is available. It cannot install firmware on Wave devices, update from the device's web interface instead.
- A **Configure** option choosing how new firmware is checked for, once a day:
  - **Via the device** (default): the device asks Ubiquiti, like its web interface does, so Home Assistant only talks to the device.
  - **From Home Assistant**: Home Assistant asks Ubiquiti directly, which also works when the device itself has no internet access.
  - **Off**: no firmware check and no update entity.
- A "Running on backup link" binary sensor, on when traffic runs over the 5 GHz backup radio instead of 60 GHz (also for GigaBeam).
- A "5 GHz remote signal" sensor, the signal of the backup link as received by the other end (disabled by default).

### Known issues

Each time a Wave device is set up, the log shows an error from `airos.base` like `Request to https://<host>/api/auth failed with status 401: Unauthorized`. This is harmless: device detection first tries an airOS login, which Wave devices reject, and then recognizes the Wave. To hide the message, add a log filter to `configuration.yaml`:

```yaml
logger:
  filters:
    airos.base:
      - "Request to https://.*/api/auth failed with status 401"
```

Note that this also hides real login failures on airOS 8 devices, narrow the pattern to the Wave addresses if needed.

## Requirements

Only tested/confirmed with airOS 8 on:

- [x] Nanostation 5AC (LOCO5AC) by @CoMPaTech
- [x] PowerBeam 5AC gen2 by @exico91

## Installation

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=CoMPaTech&repository=hAirOS&category=integration)

## Configuration

Configure this integration the usual way, requiring your username (`ubnt`), password and IP address of the airOS device.

Wave devices also have a **Configure** option for the firmware update check (see [Testing Wave support](#testing-wave-support)), other devices have no options.

## What it provides

In the current state it retrieves some information and should display the 'other device connected', connection mode, SSID and both actual data being transferred and the maximum capacity. These are displayed as `sensor`s or `binary_sensor`s though most `binary_sensor`s are disabled by default. Additionally for stations connected, child-devices are displayed with both a `binary_sensor` indicating connection and a `button` to force reconnect on the connected device (i.e. the same as the reconnect button on the default homepage of airOS

## State: BETA

Even though available does not mean it's stable yet, the HA part is solid but the class used to interact with the API is in need of improvement (e.g. better overall handling). This might also warrant having the class available as a module from pypi.

## How to install?

- Use [HACS](https://hacs.xyz)
- Navigate to the `Integrations` page and use the three-dots icon on the top right to add a custom repository.
- Use the link to this page as the URL and select 'Integrations' as the category.
- Look for `airOS` in `Integrations` and install it!

### How to add the integration to HA Core

For each device you will have to add it as an integration.

- [ ] In Home Assistant click on `Configuration`
- [ ] Click on `Integrations`
- [ ] Hit the `+` button in the right lower corner
- [ ] Search or browse for 'Ubiquiti airOS' and click it
- [ ] Enter your details

### Is it tested?

It works on my bike and Home Assistant installation :) Let me know if it works on yours!

[![SonarCloud](https://sonarcloud.io/images/project_badges/sonarcloud-black.svg)](https://sonarcloud.io/summary/new_code?id=CoMPaTech_hAirOS)

And [Home-Assistant Hassfest](https://github.com/home-assistant/actions) and [HACS validation](https://github.com/hacs/action)
