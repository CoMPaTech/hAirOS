"""Test the Ubiquiti airOS binary sensors."""

from unittest.mock import AsyncMock

from airos.data import GBEBand
import pytest
from pytest_homeassistant.common import MockConfigEntry, snapshot_platform
from syrupy.assertion import SnapshotAssertion

from homeassistant.components.airos.const import DOMAIN
from homeassistant.const import STATE_OFF, STATE_ON, STATE_UNKNOWN, Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers import entity_registry as er

from . import AirOSData, setup_integration


@pytest.mark.parametrize(
    ("ap_status_fixture"),
    [
        "airos_loco5ac_ap-ptp.json",  # v8 ptp
        "airos_liteapgps_ap_ptmp_40mhz.json",  # v8 ptmp
        "airos_NanoStation_loco_M5_v6.3.16_XM_sta.json",  # v6 XM
        "airos_NanoStation_M5_sta_v6.3.16.json",  # v6 XW
        "airos_GigaBeam_ap-ptp_v1.4.5.json",  # GigaBeam AP
        "airos_GigaBeam_sta-ptp_v1.5.1.json",  # GigaBeam station
        "airos_wave_nano_ap-ptp.json",  # Wave AP
        "airos_wave_nano_sta-ptp.json",  # Wave station
    ],
    indirect=True,
)
@pytest.mark.usefixtures("entity_registry_enabled_by_default")
async def test_all_entities(
    hass: HomeAssistant,
    snapshot: SnapshotAssertion,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    mock_airos_client: AsyncMock,
    mock_async_get_firmware_data: AsyncMock,
) -> None:
    """Test all entities."""
    await setup_integration(hass, mock_config_entry, [Platform.BINARY_SENSOR])

    await snapshot_platform(hass, entity_registry, snapshot, mock_config_entry.entry_id)


@pytest.mark.parametrize(
    "ap_status_fixture",
    ["airos_wave_nano_ap-ptp.json", "airos_GigaBeam_ap-ptp_v1.4.5.json"],
    indirect=True,
)
@pytest.mark.parametrize(
    ("active_band", "expected"),
    [
        (GBEBand.GHZ_60, STATE_OFF),
        (GBEBand.GHZ_5, STATE_ON),
        (None, STATE_UNKNOWN),
    ],
)
async def test_backup_link_active(
    hass: HomeAssistant,
    mock_config_entry: MockConfigEntry,
    entity_registry: er.EntityRegistry,
    mock_airos_client: AsyncMock,
    mock_async_get_firmware_data: AsyncMock,
    ap_status_fixture: AirOSData,
    active_band: GBEBand | None,
    expected: str,
) -> None:
    """Test the backup link sensor follows the band carrying the traffic."""
    ap_status_fixture.wireless.active_band = active_band
    await setup_integration(hass, mock_config_entry, [Platform.BINARY_SENSOR])

    entity_id = entity_registry.async_get_entity_id(
        "binary_sensor",
        DOMAIN,
        f"{ap_status_fixture.derived.mac}_backup_link_active",
    )
    assert entity_id is not None
    assert hass.states.get(entity_id).state == expected
