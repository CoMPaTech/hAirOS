"""Constants for the Ubiquiti airOS integration."""

from datetime import timedelta

DOMAIN = "airos"

SCAN_INTERVAL = timedelta(minutes=1)
UPDATE_SCAN_INTERVAL = timedelta(days=1)

MANUFACTURER = "Ubiquiti"

DEFAULT_VERIFY_SSL = False
DEFAULT_SSL = True

SECTION_ADDITIONAL_SETTINGS = "additional_settings"

# Discovery related
DEFAULT_USERNAME = "ubnt"
HOSTNAME = "hostname"
IP_ADDRESS = "ip_address"
MAC_ADDRESS = "mac_address"
DEVICE_NAME = "airOS device"

CONF_LEGACY_SSL = "legacy_ssl"

# Wave firmware update check (options flow)
CONF_FIRMWARE_CHECK = "firmware_check"
FIRMWARE_CHECK_DEVICE = "device"  # The device asks Ubiquiti, like its web UI
FIRMWARE_CHECK_HOME_ASSISTANT = "home_assistant"  # Home Assistant asks Ubiquiti
FIRMWARE_CHECK_OFF = "off"
FIRMWARE_CHECK_OPTIONS = [
    FIRMWARE_CHECK_DEVICE,
    FIRMWARE_CHECK_HOME_ASSISTANT,
    FIRMWARE_CHECK_OFF,
]
DEFAULT_FIRMWARE_CHECK = FIRMWARE_CHECK_DEVICE
