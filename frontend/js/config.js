/*
 * Configuración del frontend.
 *
 * API_BASE_DEFECTO: dirección de la API cuando frontend y backend
 * se ejecutan en el MISMO computador.
 *
 * Para conectar dos computadores distintos, NO cambies este archivo:
 * escribe la IP del computador que ejecuta el backend en la sección
 * "Inicio > Conexión con el backend" (se guarda en el navegador).
 */
const CONFIG = {
  API_BASE_DEFECTO: "http://127.0.0.1:5000/api",
  TIEMPO_ESPERA_MS: 8000,          // tiempo máximo de espera por solicitud
  INTERVALO_MAPA_MS: 15000,        // actualización automática del mapa
  CENTRO_MAPA: [5.0689, -75.5174], // centro inicial (punto ficticio de la documentación)
  ZOOM_MAPA: 13
};
