# Svitrix / AWTRIX 3 Blueprints for Home Assistant

[Versión en castellano](README.es.md)

A set of Home Assistant automation blueprints for **AWTRIX 3 / Svitrix compatible
matrix displays** (e.g. Ulanzi TC001), written from scratch against the public
[AWTRIX 3 API documentation](https://blueforcer.github.io/awtrix3/#/api).

They talk to the display directly over **MQTT**, so they work with AWTRIX,
Svitrix and any other firmware implementing the same API — no device registry
or manufacturer filter required. You only need the MQTT topic prefix of your
display (e.g. `svitrix_613070`).

## Blueprints

| Blueprint | What it does | Quick import |
|---|---|---|
| `svitrix_notify.yaml` | **Notification**: show a notification triggered by *anything* (state, event, time, webhook...), with optional conditions. Icon, colors, gradient, rainbow, RTTTL sound, background effects, hold/stack/dismiss, wake-up. No forced toggle helpers. | [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_notify.yaml) |
| `svitrix_entity_app.yaml` | **Entity app**: persistent custom app showing any entity's state. Always-on mode (temperatures, power...) or conditional mode (app appears only while the entity is active: irrigation on, heater on, person detected...). Optional progress bar for numeric states (battery %). | [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_entity_app.yaml) |
| `svitrix_weather_app.yaml` | **Weather app**: animated icon per weather condition plus temperature (from the weather entity or your own outdoor sensor). Every condition icon is configurable (LaMetric ID or local `/ICONS` file). | [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_weather_app.yaml) |
| `svitrix_rain_graph.yaml` | **Rain forecast graph**: hourly precipitation drawn as a bar or line chart (one pixel column per hour, up to 32). Can auto-hide when no rain is expected. | [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_rain_graph.yaml) |
| `svitrix_indicator.yaml` | **Corner indicator**: use one of the three corner indicators as a status light driven by any entity (solid, blink or fade). Create one automation per indicator. | [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_indicator.yaml) |

## Requirements

- Home Assistant **2025.2** or newer.
- An MQTT broker connected to Home Assistant.
- A matrix display running AWTRIX 3, Svitrix or compatible firmware, connected
  to the same broker.

## Installation

1. Copy the `blueprints/automation/svitrix/` folder into your Home Assistant
   `config/blueprints/automation/` directory.
2. Reload automations: **Developer Tools → YAML → Automations** (or restart HA).
3. Create a new automation from **Settings → Automations & Scenes → Create
   automation → blueprint**, pick one of the "Matrix Display" blueprints.

## Finding your topic prefix

The topic prefix is the base MQTT topic of the display. You can find it:

- In the display web UI (MQTT settings).
- In Home Assistant: the display's MQTT device exposes a `sensor.*_device_topic`
  entity whose state is the prefix (e.g. `svitrix_613070`).

## Custom icons

To use your own animated icons, upload GIF files (8x8 or 32x8) to the display
`/ICONS` folder and reference them by file name without extension:

```bash
curl -F "data=@sunny.gif" http://<display-ip>/edit?filename=/ICONS/sunny.gif
```

Then use `sunny` as the icon name in the blueprint. You can also use numeric
LaMetric gallery IDs directly (the display downloads them on first use).

## Notes

- **`save` option**: persisting apps in flash (`save: true`) wears the display
  flash on every update. It is disabled by default; enable it only for apps
  that change rarely.
- These blueprints are an independent implementation and are not affiliated
  with AWTRIX, Svitrix or Ulanzi.

## License

[AGPL-3.0](LICENSE)
