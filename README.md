# TOPradio

TOPradio source integration

[![Home Assistant version](https://img.shields.io/badge/Home%20Assistant-2026.11.0-41BDF4)](https://www.home-assistant.io/)

[![My Home Assistant](https://my.home-assistant.io/badges/supervisor_add_addon_repository.svg)](https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2FJurgen-DOUCHY%2FTOPradio-player)

TOPradio source integration

## Description
Adds all the TOPradio Belgium channels as media source to Homeassistant.

More info about TOPradio on https://www.topradio.be

## Installation

1. Go to **Settings → Devices & Services → Marketplace**.
2. Click **Add from link** and enter `https://github.com/Jurgen-DOUCHY/topradio`.
3. The Marketplace installs the custom component under `custom_components/topradio`.

## Supported stations

| Slug | Name | Description |
|------|------|-------------|
| `top` | TOP | De originele TOP radio stream |
| `top2` | TOP2 | TOP2 stream |
| `dance_top_1000` | DANCE TOP 1000 | DANCE TOP 1000 stream |
| `top_techno` | TOP TECHNO | TOP TECHNO stream |
| `top_retro_arena` | TOP RETRO ARENA | TOP RETRO ARENA stream |
| `top_zen` | TOP ZEN | TOP ZEN stream |
| `top_schaamteloos` | TOP SCHAAMTELOOS | TOP SCHAAMTELOOS stream |
| `top_zillion` | TOP ZILLION | TOP ZILLION stream |
| `one_world_radio` | ONE WORLD RADIO | ONE WORLD RADIO stream |
| `top_ibiza` | TOP IBIZA | Feel the vibe of the magical island |

## Configuration

The integration is a config entry for domain `topradio` with platform `SENSOR`. No extra configuration is required beyond the default settings.

## Version

![Version](https://img.shields.io/badge/v1.1.0-blue)

[View tag v1.1.0 on GitHub](https://github.com/Jurgen-DOUCHY/topradio/tags/v1.1.0)

## Conventional commits

This project uses [conventional commits](https://www.conventionalcommits.org/) for clear release history.

---

*This repository follows conventional commits and uses the Home Assistant Marketplace.*