"""Constants for the TOPradio integration."""

from __future__ import annotations

from datetime import timedelta
from typing import Final

DOMAIN: Final = "topradio"

# The Triton Digital now playing endpoint used by the TOPradio player itself.
NOW_PLAYING_URL: Final = (
    "https://np.tritondigital.com/public/nowplaying"
    "?mountName={mount}&numberToFetch=2&eventType=track"
)

# How often the now playing information of every station is refreshed.
UPDATE_INTERVAL: Final = timedelta(seconds=60)

# Entries that occupy a track slot but are not music.
NON_MUSIC_TITLES: Final = frozenset({"AD INSERT"})

STATIONS: Final = [
    {
        "slug": "top",
        "name": "TOP",
        "mount": "TOP_RADIO",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/TOP_RADIO.mp3",
        "logo": "https://api.topradio.be/images/34292.a1097ca.16-9.1000.90.jpg",
        "description": "De originele TOP radio stream.",
    },
    {
        "slug": "top2",
        "name": "TOP2",
        "mount": "TOP_ZILLION",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/TOP_ZILLION.mp3",
        "logo": "https://api.topradio.be/images/34336.0653cb2.16-9.1000.90.jpg",
        "description": "TOP2 stream.",
    },
    {
        "slug": "dance_top_1000",
        "name": "DANCE TOP 1000",
        "mount": "DANCE_TOP1000",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/DANCE_TOP1000.mp3",
        "logo": "https://api.topradio.be/images/34295.8e28d28.16-9.1000.90.jpg",
        "description": "DANCE TOP 1000 stream.",
    },
    {
        "slug": "top_techno",
        "name": "TOP TECHNO",
        "mount": "TOPSPINNING",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/TOPSPINNING.mp3",
        "logo": "https://api.topradio.be/images/34298.fbf6186.16-9.1000.90.jpg",
        "description": "TOP TECHNO stream.",
    },
    {
        "slug": "top_retro_arena",
        "name": "TOP RETRO ARENA",
        "mount": "TOPRETRO",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/TOPRETRO.mp3",
        "logo": "https://api.topradio.be/images/34296.9028e4e.16-9.1000.90.jpg",
        "description": "TOP RETRO ARENA stream.",
    },
    {
        "slug": "top_zen",
        "name": "TOP ZEN",
        "mount": "TOPZEN",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/TOPZEN.mp3",
        "logo": "https://api.topradio.be/images/34300.ccaa1b1.16-9.1000.90.jpg",
        "description": "TOP ZEN stream.",
    },
    {
        "slug": "top_schaamteloos",
        "name": "TOP SCHAAMTELOOS",
        "mount": "TOPSCHAAMTELOZE",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/TOPSCHAAMTELOZE.mp3",
        "logo": "https://api.topradio.be/images/34297.fd123ac.16-9.1000.90.jpg",
        "description": "TOP SCHAAMTELOOS stream.",
    },
    {
        "slug": "top_zillion",
        "name": "TOP ZILLION",
        "mount": "TOP_ZILLION100",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/TOP_ZILLION100.mp3",
        "logo": "https://api.topradio.be/images/35233.a8d0538.16-9.1000.90.jpg",
        "description": "TOP ZILLION stream.",
    },
    {
        "slug": "one_world_radio",
        "name": "ONE WORLD RADIO",
        "mount": "OWR_VLAABRX",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/OWR_VLAABRX.mp3",
        "logo": "https://api.topradio.be/images/22452.121aed5.16-9.1000.90.jpg",
        "description": "ONE WORLD RADIO stream.",
    },
    {
        "slug": "top_ibiza",
        "name": "TOP IBIZA",
        "mount": "TOPVERSUZ",
        "source": "https://playerservices.streamtheworld.com/api/livestream-redirect/TOPVERSUZ.mp3",
        "logo": "https://api.topradio.be/images/39818.f3d269e.16-9.1000.90.jpg",
        "description": "Feel the vibe of the magical island.",
    },
]

# Station lookups by stream URL and by slug, so media identifiers stay human
# readable and automations keep working.
STATIONS_BY_SOURCE: Final = {station["source"]: station for station in STATIONS}
STATIONS_BY_SLUG: Final = {station["slug"]: station for station in STATIONS}

ROOT_THUMBNAIL: Final = next(
    station["logo"] for station in STATIONS if station["slug"] == "top"
)
