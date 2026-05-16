# Trabajo Práctico: Automatización de Descarga de Video (Plataforma IoT)

## Objetivo
Diseñar e implementar un script automatizado capaz de interactuar con la API no documentada de una plataforma de seguridad doméstica para extraer y descargar flujos de video (MPEG-DASH) en intervalos de tiempo específicos.

## Conceptos Clave a Investigar
Para lograr el objetivo, deberás familiarizarte con los siguientes fundamentos técnicos:

* **Unix Epoch Time (Timestamp):** Qué es, cómo funciona y cómo generar marcas de tiempo exactas en milisegundos desde tu lenguaje de programación.
* **Peticiones HTTP y Estructura REST:** Manejo de verbos (POST), configuración de *Headers* (cabeceras de autenticación) y estructuración del *Payload* (cuerpo de la petición).
* **URLs Firmadas (Signed URLs):** Cómo funcionan los sistemas de almacenamiento en la nube (ej. AWS Kinesis/S3) para otorgar acceso temporal a recursos privados mediante *query parameters*.
* **Protocolos de Streaming Adaptativo (MPEG-DASH):** Comprensión básica de qué es un archivo `.mpd` (Media Presentation Description) y cómo difiere de un archivo `.mp4` estándar.
* **Ejecución de Subprocesos (Subprocesses):** Mecanismos para que tu script invoque, pase argumentos y controle la ejecución de programas binarios externos del sistema operativo.

---

## Fases de Implementación

### Fase 1: Motor de Tiempos
1. Diseña una función o método que tome como entrada una fecha/hora de inicio y una de fin (ej. 10:00 AM a 10:00 PM).
2. Convierte esos datos a marcas de tiempo Unix en milisegundos.
3. Crea un generador o bucle que produzca los timestamps correspondientes para iterar sobre ese rango (define bajo qué criterio de tiempo harás los saltos).

### Fase 2: Autorización y Petición de Recursos (El "Scout")
1. Utilizando una librería de red de alto nivel, construye una petición HTTP POST dirigida al endpoint `get-replay-url`.
2. Replica exactamente los *Headers* necesarios (incluyendo el token de sesión de usuario estático) y construye el payload inyectando dinámicamente el timestamp generado en la Fase 1.
3. *Obstáculo esperado:* Manejo de excepciones. ¿Qué debe hacer tu script si recibe un HTTP 401 (No autorizado) o un HTTP 400 (Bad Request)?

### Fase 3: Parseo de Respuestas
1. Captura la respuesta del servidor y procésala como una estructura de datos JSON.
2. Navega el árbol del JSON para extraer e individualizar únicamente el *string* que contiene la URL dinámica temporal (`play_url`).

### Fase 4: Descarga mediante Herramientas Externas (El "Worker")
1. Asegúrate de tener instalado el binario `ffmpeg` en las variables de entorno de tu sistema operativo.
2. Desde tu código, inicializa un subproceso que ejecute `ffmpeg` por consola.
3. Deberás pasarle como argumentos la URL `.mpd` obtenida en la Fase 3 y definir un nombre de archivo de salida que represente lógicamente el momento de la grabación.
4. *Obstáculo esperado:* La ejecución del subproceso debe ser bloqueante (sincrónica) para que tu script principal no avance a la siguiente hora hasta que `ffmpeg` termine de descargar todos los fragmentos y cierre el archivo local.

### Fase 5: Integración y Prevención de Bloqueos
1. Ensambla todas las fases dentro de un flujo de control automatizado.
2. Diseña e implementa un mecanismo de *Rate Limiting* (control de flujo) para introducir retrasos (sleeps) estratégicos entre descargas.
3. Establece una condición de corte limpia: el programa debe finalizar su ejecución automáticamente al procesar el último timestamp del rango.