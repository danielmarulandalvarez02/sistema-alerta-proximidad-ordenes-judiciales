# Entrega del Frontend e Integración – Integrante 3

## Sistema de Alerta de Proximidad para Órdenes Judiciales

### 1. Objetivo

Construir la interfaz gráfica del prototipo, conectarla con la API REST del backend (Integrante 2),
visualizar ubicaciones y zonas en un mapa (SCRUM-23) y documentar las pruebas de integración.

### 2. Tecnologías

| Componente | Tecnología |
|---|---|
| Interfaz | HTML5, CSS3, JavaScript (sin frameworks ni compilación) |
| Mapa | Leaflet 1.9.4 (CDN cdnjs) + teselas de OpenStreetMap |
| Comunicación | `fetch` con JSON hacia `http://127.0.0.1:5000/api` |
| Servidor local del frontend | `python -m http.server 8080` |
| Scripts de apoyo | Python 3 (solo biblioteca estándar) |

### 3. Archivos agregados

```
frontend/                       Interfaz web (ver frontend/README.md)
scripts/cliente_api.py          Cliente HTTP mínimo usado por los scripts
scripts/cargar_datos_prueba.py  Carga datos ficticios para demostración
scripts/pruebas_integracion.py  Ejecuta las 13 pruebas de integración y genera reporte
docs/frontend-integrante-3.md   Este documento
docs/guia-ejecucion-local.md    Guía paso a paso para ejecutar todo en un computador
docs/evidencias/                Reportes generados por las pruebas
```

No se modificó ningún archivo del backend ni de las pruebas del Integrante 1.

### 4. Instalación y ejecución

Requisitos: Python 3.10 o superior, Git y un navegador actualizado (Chrome, Edge o Firefox) con Internet para el mapa.

Terminal 1 – backend:

```
cd backend
python -m pip install -r requirements.txt
python run.py
```

Terminal 2 – frontend:

```
cd frontend
python -m http.server 8080
```

Navegador: <http://localhost:8080>

Datos ficticios de demostración (opcional, con el backend encendido):

```
python scripts/cargar_datos_prueba.py
```

### 5. Funcionalidades y endpoints utilizados

| Sección | Funcionalidad | Método y ruta |
|---|---|---|
| Inicio | Estado de la API | GET /api/estado |
| Inicio | Totales de registros | GET de cada listado |
| Personas | Consultar protegidas / restringidas | GET /api/personas-protegidas, GET /api/personas-restringidas |
| Personas | Registrar protegida / restringida | POST /api/personas-protegidas, POST /api/personas-restringidas |
| Órdenes | Consultar órdenes | GET /api/ordenes |
| Órdenes | Ver detalle | GET /api/ordenes/{id} |
| Órdenes | Crear orden | POST /api/ordenes |
| Órdenes | Actualizar orden | PUT /api/ordenes/{id} |
| Órdenes | Cambiar estado (ACTIVA, SUSPENDIDA, VENCIDA, FINALIZADA) | PATCH /api/ordenes/{id}/estado |
| Zonas | Consultar zonas | GET /api/zonas |
| Zonas | Registrar zona | POST /api/zonas |
| Zonas | Consultar / configurar distancia | GET y PUT /api/zonas/{id}/distancia |
| Ubicaciones | Consultar / registrar ubicación simulada | GET y POST /api/ubicaciones |
| Mapa | Marcadores de ubicaciones y zonas | GET /api/ubicaciones, GET /api/zonas |

Formatos respetados: fechas de órdenes `AAAA-MM-DD`; fecha y hora de ubicaciones ISO 8601 `AAAA-MM-DDTHH:MM:SS`;
identificadores enviados como números enteros; coordenadas como números.

### 6. Mapa (SCRUM-23)

- **Persona restringida (ubicaciones simuladas):** marcador circular rojo con la letra "R".
- **Persona protegida (zonas de protección):** marcador en rombo verde con la letra "P"; el popup muestra el nombre de la persona protegida, obtenido de la orden asociada (`GET /api/ordenes`).
- Al hacer clic en un marcador se muestra su información (persona, coordenadas y fecha; o nombre, orden, coordenadas y distancia de alerta).
- Las zonas se representan como **puntos**, igual que en el backend. No se dibujan círculos ni polígonos.
- Si la API no responde se muestra un mensaje en rojo sobre el mapa; si no carga la librería o el mapa base se informa al usuario.
- El mapa se recarga al abrir la sección, con el botón **Actualizar** y, opcionalmente, cada 15 segundos.
- Filtros para mostrar u ocultar ubicaciones y zonas.
- Clic en un punto vacío del mapa: muestra las coordenadas y permite copiarlas al formulario de zona o de ubicación.

### 7. Manejo de respuestas HTTP

| Código | Comportamiento en la interfaz |
|---|---|
| 200 | Notificación verde "operación exitosa" y recarga de la tabla |
| 201 | Notificación verde "registro creado" y recarga de la tabla |
| 400 | Notificación roja "datos inválidos" con el mensaje del backend |
| 404 | Notificación roja "recurso no encontrado" |
| 409 | Notificación roja "registro duplicado" |
| Sin respuesta | Indicador rojo "API sin conexión", mensaje con la dirección configurada; tiempo máximo de espera 8 s |

### 8. Pruebas de integración

#### 8.1 Pruebas automáticas de la API

Con el backend encendido:

```
python scripts/pruebas_integracion.py
```

El script ejecuta las 13 pruebas solicitadas con datos ficticios y guarda un reporte en
`docs/evidencias/pruebas-integracion-AAAAMMDD-HHMMSS.md`.

Resultado obtenido en la verificación previa a la entrega: **13 de 13 aprobadas**.

#### 8.2 Pruebas manuales en la interfaz

Registrar el resultado y una captura de pantalla de cada prueba en `docs/evidencias/`.

| # | Prueba | Pasos en el frontend | Resultado esperado | Resultado |
|---|---|---|---|---|
| 1 | Consultar personas | Personas → pestañas Protegidas y Restringidas | Se listan los registros del backend | OK – `prueba-01a`, `prueba-01b` |
| 2 | Registrar persona | Personas → formulario → Registrar | Notificación 201 y la persona aparece en la tabla | OK – 201, persona ID 4 – `prueba-02` |
| 3 | Consultar órdenes | Órdenes | Se listan las órdenes con nombres y estado | OK – `prueba-03` |
| 4 | Crear orden | Órdenes → + Nueva orden | Notificación 201; estado ACTIVA | OK – 201, ORD-MAN-62426 ACTIVA – `prueba-04` |
| 5 | Actualizar orden | Órdenes → Editar → cambiar fecha fin | Notificación 200; tabla actualizada | OK – 200, fin 2027-12-31 – `prueba-05a`, `prueba-05b` |
| 6 | Cambiar estado | Órdenes → Estado → SUSPENDIDA | Notificación 200 con "ACTIVA → SUSPENDIDA" | OK – 200, ACTIVA → SUSPENDIDA – `prueba-06` |
| 7 | Registrar zona | Zonas → Registrar zona | Notificación 201; zona en la tabla | OK – 201, zona ID 5 – `prueba-07` |
| 8 | Configurar distancia | Zonas → Distancia → metros | Notificación 200; tabla muestra la distancia | OK – 200, 350 m – `prueba-08` |
| 9 | Registrar ubicación | Ubicaciones → formulario | Notificación 201; ubicación en la tabla | OK – 201, ubicación ID 6 – `prueba-09` |
| 10 | Ubicación en el mapa | Mapa | Marcador rojo "R" (persona restringida) en las coordenadas registradas | OK – `prueba-10-11` |
| 11 | Zona en el mapa | Mapa | Marcador verde "P" (persona protegida) en las coordenadas registradas | OK – `prueba-10-11` |
| 12 | Datos coinciden | Clic en los marcadores y comparar con las tablas | Mismos datos que el backend | OK – popups iguales a la API – `prueba-12a`, `prueba-12b` |
| 13 | Errores | a) Persona con identificación repetida; b) Fecha fin anterior a inicio; c) Apagar el backend y abrir Mapa | a) 409; b) mensaje de datos inválidos; c) "API sin conexión" y mensaje rojo en el mapa | OK – a) 409; b) "Datos inválidos"; c) "API sin conexión" – `prueba-13a/b/c` |

Todas las pruebas usan información ficticia.

### 9. Observaciones para coordinar con el Integrante 2

1. `GET /api/ordenes/{id}` devuelve los nombres de las personas, pero no `persona_protegida_id` ni
   `persona_restringida_id`, que sí exige `PUT /api/ordenes/{id}`. El formulario de edición los identifica
   buscando el nombre completo en los listados; si hay dos personas con el mismo nombre, el usuario debe
   seleccionarlas. Se sugiere (sin haberlo modificado) agregar esos dos campos a la respuesta.
2. Las zonas sin distancia configurada responden 404 en `GET /api/zonas/{id}/distancia`; el frontend lo
   interpreta como "Sin configurar" (aparece como 404 en la consola del navegador, es esperado).

### 10. Limitaciones vigentes

- No hay autenticación ni autorización de usuarios.
- Las consultas de órdenes no tienen filtros avanzados (el buscador del frontend filtra solo lo ya cargado).
- No existe un motor de alertas automáticas; el cambio de estado no activa ni desactiva alertas.
- Las zonas son puntos geográficos, no polígonos.
- La distancia de alerta se almacena, pero no se usa para generar alertas.
- El mapa base necesita Internet; sin conexión se informa al usuario y los marcadores siguen visibles si cargó Leaflet.

---

**Responsable:** Integrante 3 – Frontend e integración.
