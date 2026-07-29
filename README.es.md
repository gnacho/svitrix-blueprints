# Blueprints Svitrix / AWTRIX 3 para Home Assistant

[English version](README.md)

Colección de blueprints de automatización de Home Assistant para **pantallas
matriciales compatibles con AWTRIX 3 / Svitrix** (p. ej. Ulanzi TC001),
escritos desde cero a partir de la
[documentación pública de la API de AWTRIX 3](https://blueforcer.github.io/awtrix3/#/api).

Hablan con la pantalla directamente por **MQTT**, así que funcionan con AWTRIX,
Svitrix y cualquier firmware que implemente la misma API. Solo tienes que
**elegir tu pantalla en un desplegable** al crear la automatización — el topic
MQTT se detecta automáticamente. (Sigue existiendo un campo de topic manual
para pantallas que no se autodescubran.)

## Blueprints

### Notificación — `svitrix_notify.yaml`

[![Importar este blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_notify.yaml)

Muestra una notificación disparada por *cualquier cosa* (estado, evento, hora,
webhook...), con condiciones opcionales. Icono, colores, degradado, arcoíris,
sonido RTTTL, efectos de fondo, hold/stack/dismiss, despertar pantalla. Sin
helpers obligatorios.

### App de entidad — `svitrix_entity_app.yaml`

[![Importar este blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_entity_app.yaml)

App personalizada persistente que muestra el estado de cualquier entidad.
Modo siempre visible (temperaturas, potencia...) o modo condicional (la app
solo aparece mientras la entidad está activa: riego encendido, calentador,
persona detectada...). Barra de progreso opcional para estados numéricos
(% batería).

### App del tiempo — `svitrix_weather_app.yaml`

[![Importar este blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_weather_app.yaml)

Icono animado según la condición meteorológica más la temperatura (de la
entidad weather o de tu propio sensor exterior). Cada icono de condición es
configurable (ID de LaMetric o fichero local en `/ICONS`).

### Gráfico de lluvia — `svitrix_rain_graph.yaml`

[![Importar este blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_rain_graph.yaml)

Precipitación por horas dibujada como gráfico de barras o líneas (una columna
de píxel por hora, hasta 32). Puede ocultarse automáticamente cuando no se
espera lluvia.

### Indicador de esquina — `svitrix_indicator.yaml`

[![Importar este blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fgnacho%2Fsvitrix-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsvitrix%2Fsvitrix_indicator.yaml)

Usa uno de los tres indicadores de esquina como luz de estado controlada por
cualquier entidad (fijo, parpadeo o fundido). Crea una automatización por
indicador.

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

## Elegir tu pantalla

Todos los blueprints empiezan con un desplegable **Pantalla(s)** que lista tus
dispositivos AWTRIX / Svitrix (cualquier dispositivo MQTT del fabricante
"Blueforcer", que cubre ambos firmwares). Selecciona una o varias pantallas y
listo — el blueprint lee el topic MQTT de la propia entidad
`sensor.*_device_topic` de la pantalla.

Si tu pantalla **no** aparece en el desplegable (por ejemplo, si Home
Assistant no la ha autodescubierto), despliega la sección **Avanzado** y
escribe su prefijo de topic MQTT a mano (p. ej. `svitrix_613070`). Lo
encontrarás en la web de la pantalla (configuración MQTT).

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

## Validación de iconos (opcional)

Los blueprints con campo de icono (Notificación, App de entidad, App del
tiempo) pueden avisarte con una notificación persistente si un **ID numérico
de LaMetric no existe** (la galería devuelve HTTP 404). Los blueprints no
pueden hacer llamadas HTTP por sí mismos, así que hace falta este pequeño
`shell_command` una sola vez en tu `configuration.yaml`:

```yaml
shell_command:
  check_lametric_icon: "curl -s -o /dev/null -w '%{http_code}' https://developer.lametric.com/content/apps/icon_thumbs/{{ icon_id }}"
```

Después recarga los shell commands (**Herramientas de desarrollo → YAML →
Shell commands**) o reinicia Home Assistant una vez. Puedes desactivar la
comprobación en cada automatización con el interruptor **Validate icon** de la
sección *Advanced*.

Notas:

- Si el `shell_command` no existe, la validación se omite en silencio y todo
  lo demás funciona con normalidad.
- Para no machacar la galería, App de entidad y App del tiempo solo validan
  ante cambios de estado/tiempo, no en su refresco periódico.
- Los iconos por nombre (tus propios ficheros en `/ICONS`) no se validan —
  solo los IDs numéricos de LaMetric.

## Notas

- **Opción `save`**: persistir apps en flash (`save: true`) desgasta la flash
  de la pantalla en cada actualización. Está desactivado por defecto;
  actívalo solo para apps que cambien poco.
- Estos blueprints son una implementación independiente y no están afiliados
  a AWTRIX, Svitrix ni Ulanzi.

## Licencia

[AGPL-3.0](LICENSE)
