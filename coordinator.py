"""Data update coordinator for TOPradio now playing information."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
import logging
from typing import Final
from xml.etree import ElementTree

from aiohttp import ClientError, ClientSession
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import (
    DOMAIN,
    NON_MUSIC_TITLES,
    NOW_PLAYING_URL,
    STATIONS,
    UPDATE_INTERVAL,
)

_LOGGER = logging.getLogger(__name__)

REQUEST_TIMEOUT: Final = 10


@dataclass(frozen=True, slots=True)
class NowPlaying:
    """Represent what a station is playing right now."""

    title: str
    artist: str | None


class TopradioCoordinator(DataUpdateCoordinator[dict[str, NowPlaying]]):
    """Fetch the now playing information of every TOPradio station."""

    def __init__(self, hass: HomeAssistant) -> None:
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=UPDATE_INTERVAL,
        )

    async def _async_update_data(self) -> dict[str, NowPlaying]:
        """Fetch the now playing information of every station."""
        session = async_get_clientsession(self.hass)
        results = await asyncio.gather(
            *(self._async_fetch_station(session, station) for station in STATIONS)
        )

        data: dict[str, NowPlaying] = dict(self.data or {})
        for station, now_playing in zip(STATIONS, results, strict=True):
            if now_playing is not None:
                data[station["slug"]] = now_playing
        return data

    async def _async_fetch_station(
        self, session: ClientSession, station: dict[str, str]
    ) -> NowPlaying | None:
        """Fetch the now playing information of a single station."""
        url = NOW_PLAYING_URL.format(mount=station["mount"])
        try:
            async with asyncio.timeout(REQUEST_TIMEOUT):
                async with session.get(url) as response:
                    response.raise_for_status()
                    payload = await response.read()
        except (ClientError, TimeoutError, OSError) as err:
            _LOGGER.debug(
                "Could not fetch now playing for %s: %s", station["name"], err
            )
            return None

        try:
            root = ElementTree.fromstring(payload)
        except ElementTree.ParseError as err:
            _LOGGER.debug(
                "Invalid now playing response for %s: %s", station["name"], err
            )
            return None

        for entry in root.findall("nowplaying-info"):
            properties = {
                prop.get("name"): (prop.text or "").strip()
                for prop in entry.findall("property")
            }
            title = properties.get("cue_title", "")
            if not title or title in NON_MUSIC_TITLES:
                continue
            return NowPlaying(
                title=title,
                artist=properties.get("track_artist_name") or None,
            )

        return None
