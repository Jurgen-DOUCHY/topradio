"""Media source for the TOPradio stations."""

from __future__ import annotations

import json

from homeassistant.components.media_player import MediaClass
from homeassistant.components.media_source import (
    MediaSource,
    MediaSourceItem,
    PlayMedia,
)
from homeassistant.components.media_source.models import BrowseMediaSource
from homeassistant.core import HomeAssistant

from .const import DOMAIN, ROOT_THUMBNAIL, STATIONS, STATIONS_BY_SOURCE


async def async_get_media_source(hass: HomeAssistant) -> MediaSource:
    """Return the TOPradio media source."""
    return TopradioSource(hass)


class TopradioSource(MediaSource):
    """Expose the TOPradio stations as a media source."""

    name: str = "TOPradio"

    def __init__(self, hass: HomeAssistant) -> None:
        """Initialize the media source."""
        super().__init__(DOMAIN)
        self.hass = hass

    async def async_resolve_media(self, item: MediaSourceItem) -> PlayMedia:
        """Resolve a media item to a playable stream."""
        if station := STATIONS_BY_SOURCE.get(item.identifier):
            return PlayMedia(station["source"], "audio/mpeg")

        # Older media identifiers stored the whole station as JSON.
        try:
            stored = json.loads(item.identifier)
        except (json.JSONDecodeError, TypeError):
            stored = None
        if isinstance(stored, dict) and stored.get("source"):
            return PlayMedia(stored["source"], "audio/mpeg")

        # Anything else is treated as a stream URL, like before.
        return PlayMedia(item.identifier, "audio/mpeg")

    async def async_browse_media(self, item: MediaSourceItem) -> BrowseMediaSource:
        """Browse the available stations."""
        children = [
            BrowseMediaSource(
                domain=DOMAIN,
                identifier=station["source"],
                media_class=MediaClass.MUSIC,
                media_content_type="audio/mpeg",
                title=station["name"],
                can_play=True,
                can_expand=False,
                thumbnail=station["logo"],
            )
            for station in STATIONS
        ]

        return BrowseMediaSource(
            domain=DOMAIN,
            identifier=None,
            media_class=MediaClass.DIRECTORY,
            media_content_type="audio/mpeg",
            title="TOPradio",
            can_play=False,
            can_expand=True,
            children=children,
            children_media_class=MediaClass.MUSIC,
            thumbnail=ROOT_THUMBNAIL,
        )
