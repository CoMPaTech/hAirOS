"""Test the Ubiquiti airOS firmware update."""

from unittest.mock import ANY, AsyncMock, MagicMock, patch

from airos.exceptions import (
    AirOSConnectionAuthenticationError,
    AirOSDeviceConnectionError,
    AirOSException,
    AirOSKeyDataMissingError,
    AirOSNotSupportedError,
)
import pytest
from pytest_homeassistant.common import MockConfigEntry

from homeassistant.components.airos.const import (
    CONF_FIRMWARE_CHECK,
    DOMAIN,
    FIRMWARE_CHECK_HOME_ASSISTANT,
    FIRMWARE_CHECK_OFF,
)
from homeassistant.components.update import (
    UpdateEntityFeature,
    UpdateEntityStateAttribute,
)
from homeassistant.config_entries import ConfigEntryState
from homeassistant.const import (
    ATTR_SUPPORTED_FEATURES,
    STATE_OFF,
    STATE_ON,
    STATE_UNAVAILABLE,
    Platform,
)
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import entity_registry as er

from . import setup_integration


@pytest.mark.parametrize(
    ("ap_status_fixture", "ap_firmware_fixture", "entity_id"),
    [
        ("airos_loco5ac_ap-ptp.json", True, "update.nanostation_5ac_ap_name_firmware"),
        ("airos_liteapgps_ap_ptmp_40mhz.json", True, "update.house_bridge_firmware"),
    ],
    indirect=["ap_status_fixture", "ap_firmware_fixture"],
)
async def test_update_entity(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    mock_airos_client: AsyncMock,
    mock_async_get_firmware_data: AsyncMock,
    entity_id: str,
) -> None:
    """Test the firmware update entity behavior."""
    await setup_integration(hass, mock_config_entry, [Platform.UPDATE])

    entries = er.async_entries_for_config_entry(
        entity_registry, mock_config_entry.entry_id
    )
    update_entities = [e for e in entries if e.domain == "update"]

    assert len(update_entities) == 1
    assert update_entities[0].entity_id == entity_id

    state = hass.states.get(entity_id)
    assert state is not None

    await hass.services.async_call(
        "update",
        "install",
        {"entity_id": entity_id},
        blocking=True,
    )

    mock_airos_client.update_check.assert_awaited()
    mock_airos_client.download.assert_awaited()
    mock_airos_client.install.assert_awaited()

    await hass.async_block_till_done()
    new_state = hass.states.get(entity_id)
    assert new_state is not None


@pytest.mark.parametrize(
    "ap_status_fixture",
    [
        "airos_NanoStation_loco_M5_v6.3.16_XM_sta.json",
        "airos_NanoStation_M5_sta_v6.3.16.json",
    ],
    indirect=True,
)
async def test_no_update_entity(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    mock_airos_client: AsyncMock,
    mock_async_get_firmware_data: AsyncMock,
    ap_firmware_fixture: dict[str, bool],
) -> None:
    """Test the firmware update entity behavior is not implemented."""
    await setup_integration(hass, mock_config_entry, [Platform.UPDATE])

    entries = er.async_entries_for_config_entry(
        entity_registry, mock_config_entry.entry_id
    )
    update_entities = [e for e in entries if e.domain == "update"]

    assert not update_entities


@pytest.mark.parametrize(
    ("ap_status_fixture", "ap_firmware_fixture", "exception", "translation_key"),
    [
        (
            "airos_loco5ac_ap-ptp.json",
            True,
            AirOSConnectionAuthenticationError,
            "update_connection_authentication_error",
        ),
        (
            "airos_liteapgps_ap_ptmp_40mhz.json",
            True,
            AirOSDeviceConnectionError,
            "update_error",
        ),
    ],
    indirect=["ap_status_fixture", "ap_firmware_fixture"],
)
async def test_update_failure(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    mock_airos_client: AsyncMock,
    mock_async_get_firmware_data: AsyncMock,
    exception: AirOSException,
    translation_key: str,
) -> None:
    """Test the firmware update entity behavior."""
    await setup_integration(hass, mock_config_entry, [Platform.UPDATE])

    entries = er.async_entries_for_config_entry(
        entity_registry, mock_config_entry.entry_id
    )
    update_entities = [e for e in entries if e.domain == "update"]

    assert len(update_entities) == 1
    entity_id = update_entities[0].entity_id

    state = hass.states.get(entity_id)
    assert state is not None

    mock_airos_client.download.side_effect = exception

    with pytest.raises(HomeAssistantError) as exc:
        await hass.services.async_call(
            "update",
            "install",
            {"entity_id": entity_id},
            blocking=True,
        )

    assert exc.value.translation_key == translation_key


WAVE_FIRMWARE = "GMC.ipq5018.v4.1.2.df6966da.261019.0949"
WAVE_UPDATE_AVAILABLE = {
    "update": True,
    "version": "4.2.0",
    "changelog": "https://example.com/changelog.txt",
}


def _wave_entry(
    mock_config_entry: MockConfigEntry, firmware_check: str
) -> MockConfigEntry:
    """Return a copy of the mocked entry with a firmware check option."""
    return MockConfigEntry(
        title=mock_config_entry.title,
        domain=DOMAIN,
        data=dict(mock_config_entry.data),
        unique_id=mock_config_entry.unique_id,
        options={CONF_FIRMWARE_CHECK: firmware_check},
    )


def _update_entity_ids(
    entity_registry: er.EntityRegistry, entry: MockConfigEntry
) -> list[str]:
    return [
        e.entity_id
        for e in er.async_entries_for_config_entry(entity_registry, entry.entry_id)
        if e.domain == "update"
    ]


@pytest.mark.parametrize(
    "ap_status_fixture", ["airos_wave_nano_ap-ptp.json"], indirect=True
)
async def test_wave_update_entity_via_device(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    mock_airos_client: AsyncMock,
    mock_airos_wave_class: MagicMock,
    mock_async_get_firmware_data: AsyncMock,
) -> None:
    """Test the default Wave firmware check asks the device, without install."""
    mock_airos_client.update_check.return_value = WAVE_UPDATE_AVAILABLE
    await setup_integration(hass, mock_config_entry, [Platform.UPDATE])

    mock_airos_wave_class.assert_called_once_with(
        host=ANY,
        username=ANY,
        password=ANY,
        session=ANY,
        use_ssl=ANY,
        online_update_check=True,
    )
    mock_airos_client.update_check.assert_awaited_once()

    (entity_id,) = _update_entity_ids(entity_registry, mock_config_entry)
    state = hass.states.get(entity_id)
    assert state.state == STATE_ON
    assert state.attributes[UpdateEntityStateAttribute.LATEST_VERSION] == "4.2.0"
    assert not state.attributes[ATTR_SUPPORTED_FEATURES] & UpdateEntityFeature.INSTALL


@pytest.mark.parametrize(
    "ap_status_fixture", ["airos_wave_nano_ap-ptp.json"], indirect=True
)
async def test_wave_update_entity_from_home_assistant(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    mock_airos_client: AsyncMock,
    mock_airos_wave_class: MagicMock,
    mock_async_get_firmware_data: AsyncMock,
) -> None:
    """Test Home Assistant can ask Ubiquiti itself instead of the device."""
    entry = _wave_entry(mock_config_entry, FIRMWARE_CHECK_HOME_ASSISTANT)

    with patch(
        "homeassistant.components.airos.async_wave_update_check",
        return_value={"update": False, "version": "4.1.2"},
    ) as mock_check:
        await setup_integration(hass, entry, [Platform.UPDATE])

    assert mock_airos_wave_class.call_args.kwargs["online_update_check"] is False
    mock_check.assert_awaited_once_with(ANY, WAVE_FIRMWARE)
    mock_airos_client.update_check.assert_not_awaited()

    (entity_id,) = _update_entity_ids(entity_registry, entry)
    assert hass.states.get(entity_id).state == STATE_OFF


@pytest.mark.parametrize(
    "ap_status_fixture", ["airos_wave_nano_ap-ptp.json"], indirect=True
)
async def test_wave_update_check_off(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    mock_airos_client: AsyncMock,
    mock_airos_wave_class: MagicMock,
    mock_async_get_firmware_data: AsyncMock,
) -> None:
    """Test no firmware check and no update entity when turned off."""
    entry = _wave_entry(mock_config_entry, FIRMWARE_CHECK_OFF)
    await setup_integration(hass, entry, [Platform.UPDATE])

    assert mock_airos_wave_class.call_args.kwargs["online_update_check"] is False
    mock_airos_client.update_check.assert_not_awaited()
    assert entry.runtime_data.firmware is None
    assert not _update_entity_ids(entity_registry, entry)


@pytest.mark.parametrize(
    "ap_status_fixture", ["airos_wave_nano_ap-ptp.json"], indirect=True
)
@pytest.mark.parametrize(
    "exception",
    [
        AirOSDeviceConnectionError,  # Firmware server unreachable
        AirOSNotSupportedError,  # Firmware without the device proxy
        AirOSKeyDataMissingError,  # Unknown firmware build string
    ],
)
async def test_wave_update_check_failure(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    mock_airos_client: AsyncMock,
    mock_async_get_firmware_data: AsyncMock,
    exception: type[Exception],
) -> None:
    """Test a failing firmware check does not block setup."""
    mock_airos_client.update_check.side_effect = exception
    await setup_integration(hass, mock_config_entry, [Platform.UPDATE])

    assert mock_config_entry.state is ConfigEntryState.LOADED
    (entity_id,) = _update_entity_ids(entity_registry, mock_config_entry)
    assert hass.states.get(entity_id).state == STATE_UNAVAILABLE
