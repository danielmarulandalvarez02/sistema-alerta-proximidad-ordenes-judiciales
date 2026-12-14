# Frontend – Sistema de Alerta de Proximidad

Interfaz web (HTML, CSS y JavaScript sin frameworks) que consume la API REST del backend Flask.
El mapa usa [Leaflet](https://leafletjs.com/) con teselas de OpenStreetMap (requiere Internet).

## Ejecutar

1. Inicia el backend (en otra terminal):

   ```
   cd backend
   python run.py
   ```

2. Inicia el frontend desde esta carpeta:

   ```
   cd frontend
   python -m http.server 8080
   ```

3. Abre en el navegador: <http://localhost:8080>

No se necesita instalar nada adicional para el frontend.

## Dirección de la API

- Por defecto: `http://127.0.0.1:5000/api` (definida en `js/config.js`).
- Para usar el backend de otro computador, escribe su IP en **Inicio → Conexión con el backend**
  (por ejemplo `http://192.168.1.20:5000/api`). El valor se guarda en el navegador.

## Estructura

```
frontend/
├── index.html          Estructura de la interfaz (secciones y formularios)
├── css/estilos.css     Estilos
└── js/
    ├── config.js       Dirección por defecto de la API y parámetros del mapa
    ├── api.js          Cliente de la API (rutas, métodos HTTP y manejo de errores)
    ├── ui.js           Notificaciones, modal, tablas y utilidades
    ├── personas.js     Personas protegidas y restringidas
    ├── ordenes.js      Órdenes: consulta, detalle, creación, edición y estado
    ├── zonas.js        Zonas de protección y distancias de alerta
    ├── ubicaciones.js  Ubicaciones simuladas
    ├── mapa.js         Mapa (SCRUM-23)
    └── app.js          Navegación y arranque
```

Documentación completa: `docs/frontend-integrante-3.md`.
