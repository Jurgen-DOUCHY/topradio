"""Services for the TOPradio integration."""

from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol

from homeassistant.components.media_player import (
    ATTR_MEDIA_CONTENT_ID,
    ATTR_MEDIA_CONTENT_TYPE,
    ATTR_MEDIA_EXTRA,
)
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import target

from .const import DOMAIN, STATIONS_BY_SLUG, STATIONS_BY_SOURCE
from .coordinator import NowPlaying

_LOGGER = logging.getLogger(__name__)

SERVICE_PLAY = "play"
SERVICE_REFRESH = "refresh"

PLAY_SCHEMA = cv.make_entity_service_schema(
    {vol.Required("station"): cv.string}
)
REFRESH_SCHEMA = cv.make_entity_service_schema(
    {vol.Optional("station"): cv.string}
)

MEDIA_SOURCE_PREFIX = f"media-source://{DOMAIN}/"
ACTIVE_STATES = {"playing", "buffering", "paused"}


def _async_current_track(hass: HomeAssistant, slug: str) -> NowPlaying | None:
    """Return the track a station is playing according to the coordinator."""
    for coordinator in hass.data.get(DOMAIN, {}).values():
        if coordinator.data:
            return coordinator.data.get(slug)
    return None


def _station_for_content_id(content_id: str | None) -> dict[str, str] | None:
    """Return the station that belongs to a media player content id."""
    if not content_id:
        return None
    if station := STATIONS_BY_SOURCE.get(content_id):
        return station
    if content_id.startswith(MEDIA_SOURCE_PREFIX):
        return STATIONS_BY_SOURCE.get(content_id.removeprefix(MEDIA_SOURCE_PREFIX))
    return None


def _build_metadata(station: dict[str, str], now_playing: NowPlaying | None) -> dict:
    """Build Cast/music metadata so the player shows artwork and track."""
    metadata: dict[str, Any] = {
        "metadataType": 3,  # MusicTrackMediaMetadata
        "title": now_playing.title if now_playing else station["name"],
        "artist": (
            now_playing.artist if now_playing and now_playing.artist else "TOPradio"
        ),
        "albumName": station["name"],
        "images": [{"url": station["logo"]}],
    }
    return metadata


async def async_register_services(hass: HomeAssistant) -> None:
    """Register the TOPradio services."""
    if hass.services.has_service(DOMAIN, SERVICE_PLAY):
        return

    async def _async_play_station(call: ServiceCall) -> None:
        """Play a station on the selected media players."""
        station = STATIONS_BY_SLUG.get(call.data["station"])
        if station is None:
            raise ServiceValidationError(
                translation_domain=DOMAIN,
                translation_key="unknown_station",
                translation_placeholders={"station": call.data["station"]},
            )

        selection = target.TargetSelection(call.data)
        referenced = target.async_extract_referenced_entity_ids(hass, selection)
        entity_ids = sorted(
            entity_id
            for entity_id in referenced.referenced | referenced.indirectly_referenced
            if entity_id.startswith("media_player.")
        )
        if not entity_ids:
            raise ServiceValidationError(
                translation_domain=DOMAIN,
                translation_key="no_media_player",
            )

        now_playing = _async_current_track(hass, station["slug"])
        metadata = _build_metadata(station, now_playing)
        _LOGGER.debug("Playing %s on %s with %s", station["name"], entity_ids, metadata)

        for entity_id in entity_ids:
            await hass.services.async_call(
                "media_player",
                "play_media",
                {
                    ATTR_MEDIA_CONTENT_ID: station["source"],
                    ATTR_MEDIA_CONTENT_TYPE: "audio/mpeg",
                    ATTR_MEDIA_EXTRA: {"metadata": metadata},
                },
                target={"entity_id": entity_id},
                blocking=True,
            )

    async def _async_refresh_now_playing(call: ServiceCall) -> None:
        """Refresh the metadata of the station a player is already playing."""
        station_override = call.data.get("station")
        selection = target.TargetSelection(call.data)
        referenced = target.async_extract_referenced_entity_ids(hass, selection)
        entity_ids = sorted(
            entity_id
            for entity_id in referenced.referenced | referenced.indirectly_referenced
            if entity_id.startswith("media_player.")
        )
        if not entity_ids:
            raise ServiceValidationError(
                translation_domain=DOMAIN,
                translation_key="no_media_player",
            )

        refreshed = 0
        for entity_id in entity_ids:
            state = hass.states.get(entity_id)
            if state is None or state.state not in ACTIVE_STATES:
                continue
            station = (
                STATIONS_BY_SLUG.get(station_override)
                if station_override
                else _station_for_content_id(
                    state.attributes.get(ATTR_MEDIA_CONTENT_ID)
                )
            )
            if station is None:
                continue

            metadata = _build_metadata(
                station, _async_current_track(hass, station["slug"])
            )
            await hass.services.async_call(
                "media_player",
                "play_media",
                {
                    ATTR_MEDIA_CONTENT_ID: station["source"],
                    ATTR_MEDIA_CONTENT_TYPE: "audio/mpeg",
                    ATTR_MEDIA_EXTRA: {"metadata": metadata},
                },
                target={"entity_id": entity_id},
                blocking=True,
            )
            refreshed += 1

        if not refreshed:
            raise ServiceValidationError(
                translation_domain=DOMAIN,
                translation_key="nothing_to_refresh",
            )

    hass.services.async_register(
        DOMAIN, SERVICE_PLAY, _async_play_station, schema=PLAY_SCHEMA
    )
    hass.services.async_register(
        DOMAIN, SERVICE_REFRESH, _async_refresh_now_playing, schema=REFRESH_SCHEMA
    )


async def async_unregister_services(hass: HomeAssistant) -> None:
    """Remove the TOPradio services."""
    if hass.services.has_service(DOMAIN, SERVICE_PLAY):
        hass.services.async_remove(DOMAIN, SERVICE_PLAY)
    if hass.services.has_service(DOMAIN, SERVICE_REFRESH):
        hass.services.async_remove(DOMAIN, SERVICE_REFRESH)
