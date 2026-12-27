"""Now playing sensors for the TOPradio integration."""

from __future__ import annotations

from typing import Any

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, STATIONS
from .coordinator import NowPlaying, TopradioCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up one now playing sensor per station."""
    coordinator: TopradioCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        TopradioNowPlayingSensor(coordinator, entry, station)
        for station in STATIONS
    )


class TopradioNowPlayingSensor(CoordinatorEntity[TopradioCoordinator], SensorEntity):
    """Represent what a station is playing right now."""

    _attr_has_entity_name = True
    _attr_icon = "mdi:music-note"

    def __init__(
        self,
        coordinator: TopradioCoordinator,
        entry: ConfigEntry,
        station: dict[str, str],
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        self._station = station
        self._attr_name = station["name"]
        self._attr_unique_id = f"{DOMAIN}_{station['slug']}_now_playing"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="TOPradio",
            manufacturer="TOPradio",
            model="Webplayer",
            entry_type=DeviceEntryType.SERVICE,
            configuration_url="https://www.topradio.be",
        )

    @property
    def _now_playing(self) -> NowPlaying | None:
        """Return the now playing information of this station."""
        return self.coordinator.data.get(self._station["slug"])

    @property
    def native_value(self) -> str | None:
        """Return the title of the track that is playing."""
        return self._now_playing.title if self._now_playing else None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Return the artist, station and artwork of the current track."""
        now_playing = self._now_playing
        return {
            "station": self._station["name"],
            "artist": now_playing.artist if now_playing else None,
            "artwork": self._station["logo"],
            "stream": self._station["source"],
        }
