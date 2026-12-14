/*
 * Cliente de la API REST del backend (Flask).
 * Todas las rutas y nombres de campos son los definidos en
 * docs/entrega-backend-integrante-3.md (no modificar sin coordinar con el Integrante 2).
 */

class ApiError extends Error {
  constructor(estado, mensaje, datos) {
    super(mensaje);
    this.estado = estado; // 0 = sin conexión / tiempo agotado
    this.datos = datos;
  }
}

const Api = {
  obtenerBase() {
    return (localStorage.getItem("api_base") || CONFIG.API_BASE_DEFECTO).replace(/\/+$/, "");
  },

  guardarBase(url) {
    if (url) localStorage.setItem("api_base", url.replace(/\/+$/, ""));
    else localStorage.removeItem("api_base");
  },

  async solicitar(metodo, ruta, cuerpo) {
    const controlador = new AbortController();
    const temporizador = setTimeout(() => controlador.abort(), CONFIG.TIEMPO_ESPERA_MS);
    const opciones = { method: metodo, headers: {}, signal: controlador.signal };

    if (cuerpo !== undefined) {
      opciones.headers["Content-Type"] = "application/json";
      opciones.body = JSON.stringify(cuerpo);
    }

    let respuesta;
    try {
      respuesta = await fetch(this.obtenerBase() + ruta, opciones);
    } catch (e) {
      const motivo = e.name === "AbortError" ? "tiempo de espera agotado" : "sin respuesta";
      throw new ApiError(0, `No se pudo conectar con la API (${motivo}). Verifica que el backend esté en ejecución en ${this.obtenerBase()}.`);
    } finally {
      clearTimeout(temporizador);
    }

    let datos = null;
    try { datos = await respuesta.json(); } catch (_) { /* respuesta sin JSON */ }

    if (!respuesta.ok) {
      let mensaje = (datos && datos.error) || `Error HTTP ${respuesta.status}`;
      if (datos && Array.isArray(datos.estados_permitidos)) {
        mensaje += `. Permitidos: ${datos.estados_permitidos.join(", ")}`;
      }
      throw new ApiError(respuesta.status, mensaje, datos);
    }
    return datos;
  },

  // ----- Estado -----
  estado: () => Api.solicitar("GET", "/estado"),

  // ----- Personas -----
  listarPersonas: (tipo) => Api.solicitar("GET", `/personas-${tipo}`),
  registrarPersona: (tipo, datos) => Api.solicitar("POST", `/personas-${tipo}`, datos),

  // ----- Órdenes -----
  listarOrdenes: () => Api.solicitar("GET", "/ordenes"),
  obtenerOrden: (id) => Api.solicitar("GET", `/ordenes/${id}`),
  crearOrden: (datos) => Api.solicitar("POST", "/ordenes", datos),
  actualizarOrden: (id, datos) => Api.solicitar("PUT", `/ordenes/${id}`, datos),
  cambiarEstado: (id, estado) => Api.solicitar("PATCH", `/ordenes/${id}/estado`, { estado }),

  // ----- Zonas y distancias -----
  listarZonas: () => Api.solicitar("GET", "/zonas"),
  registrarZona: (datos) => Api.solicitar("POST", "/zonas", datos),
  obtenerDistancia: (zonaId) => Api.solicitar("GET", `/zonas/${zonaId}/distancia`),
  configurarDistancia: (zonaId, metros) => Api.solicitar("PUT", `/zonas/${zonaId}/distancia`, { distancia_metros: metros }),

  // ----- Ubicaciones -----
  listarUbicaciones: () => Api.solicitar("GET", "/ubicaciones"),
  registrarUbicacion: (datos) => Api.solicitar("POST", "/ubicaciones", datos)
};

/* Devuelve la distancia configurada de una zona o null si aún no tiene (404). */
async function distanciaDeZona(zonaId) {
  try {
    const r = await Api.obtenerDistancia(zonaId);
    return r.distancia_metros;
  } catch (e) {
    if (e.estado === 404) return null;
    throw e;
  }
}
