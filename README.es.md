# Blueprints Svitrix / AWTRIX 3 para Home Assistant

[English version](README.md)

Colección de blueprints de automatización de Home Assistant para **pantallas
matriciales compatibles con AWTRIX 3 / Svitrix** (p. ej. Ulanzi TC001),
escritos desde cero a partir de la
[documentación pública de la API de AWTRIX 3](https://blueforcer.github.io/awtrix3/#/api).

Hablan con la pantalla directamente por **MQTT**, así que funcionan con AWTRIX,
Svitrix y cualquier firmware que implemente la misma API — sin depender del
registro de dispositivos ni de filtros por fabricante. Solo necesitas el
prefijo de topic MQTT de tu pantalla (p. ej. `svitrix_613070`).

## Blueprints

| Blueprint | Qué hace | Importación rápida |
|---|---|---|
| `svitrix_notify.yaml` | **Notificación**: muestra una notificación disparada por *cualquier cosa* (estado, evento, hora, webhook...), con condiciones opcionales. Icono, colores, degradado, arcoíris, sonido RTTTL, efectos de fondo, hold/stack/dismiss, despertar pantalla. Sin helpers obligatorios. | [![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_notify.yaml) |
| `svitrix_entity_app.yaml` | **App de entidad**: app personalizada persistente que muestra el estado de cualquier entidad. Modo siempre visible (temperaturas, potencia...) o modo condicional (la app solo aparece mientras la entidad está activa: riego encendido, calentador, persona detectada...). Barra de progreso opcional para estados numéricos (% batería). | [![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_entity_app.yaml) |
| `svitrix_weather_app.yaml` | **App del tiempo**: icono animado según la condición meteorológica más la temperatura (de la entidad weather o de tu propio sensor exterior). Cada icono de condición es configurable (ID de LaMetric o fichero local en `/ICONS`). | [![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_weather_app.yaml) |
| `svitrix_rain_graph.yaml` | **Gráfico de lluvia**: precipitación por horas dibujada como gráfico de barras o líneas (una columna de píxel por hora, hasta 32). Puede ocultarse automáticamente cuando no se espera lluvia. | [![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_rain_graph.yaml) |
| `svitrix_indicator.yaml` | **Indicador de esquina**: usa uno de los tres indicadores de esquina como luz de estado controlada por cualquier entidad (fijo, parpadeo o fundido). Crea una automatización por indicador. | [![Importar](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_indicator.yaml) |

## Requisitos

- Home Assistant **2025.2** o superior.
- Un broker MQTT conectado a Home Assistant.
- Una pantalla matricial con AWTRIX 3, Svitrix o firmware compatible,
  conectada al mismo broker.

## Instalación

1. Copia la carpeta `blueprints/automation/svitrix/` dentro del directorio
   `config/blueprints/automation/` de tu Home Assistant.
2. Recarga las automatizaciones: **Herramientas de desarrollo → YAML →
   Automatizaciones** (o reinicia HA).
3. Crea una automatización nueva desde **Ajustes → Automatizaciones y escenas
   → Crear automatización → blueprint**, y elige uno de los blueprints
   "Matrix Display".

## Encontrar tu prefijo de topic

El prefijo de topic es el topic MQTT base de la pantalla. Puedes encontrarlo:

- En la web de la pantalla (configuración MQTT).
- En Home Assistant: el dispositivo MQTT de la pantalla expone una entidad
  `sensor.*_device_topic` cuyo estado es el prefijo (p. ej. `svitrix_613070`).

## Iconos personalizados

Para usar tus propios iconos animados, sube ficheros GIF (8x8 o 32x8) a la
carpeta `/ICONS` de la pantalla y referéncialos por nombre de fichero sin
extensión:

```bash
curl -F "data=@sunny.gif" http://<ip-pantalla>/edit?filename=/ICONS/sunny.gif
```

Después usa `sunny` como nombre de icono en el blueprint. También puedes usar
IDs numéricos de la galería LaMetric directamente (la pantalla los descarga la
primera vez).

## Notas

- **Opción `save`**: persistir apps en flash (`save: true`) desgasta la flash
  de la pantalla en cada actualización. Está desactivado por defecto;
  actívalo solo para apps que cambien poco.
- Estos blueprints son una implementación independiente y no están afiliados
  a AWTRIX, Svitrix ni Ulanzi.

## Licencia

[AGPL-3.0](LICENSE)
