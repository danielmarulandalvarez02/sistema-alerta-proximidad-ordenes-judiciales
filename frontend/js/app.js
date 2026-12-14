/* Navegación, verificación de la API y arranque de la aplicación. */

const App = {
  seccionActual: "inicio",

  async irA(seccion, despues) {
    this.seccionActual = seccion;
    document.querySelectorAll(".nav-item").forEach((b) => b.classList.toggle("activo", b.dataset.seccion === seccion));
    document.querySelectorAll(".seccion").forEach((s) => s.classList.toggle("activa", s.id === `seccion-${seccion}`));

    const cargadores = {
      inicio: () => this.refrescarResumen(),
      personas: () => Personas.cargar(),
      ordenes: () => Ordenes.cargar(),
      zonas: () => Zonas.cargar(),
      ubicaciones: () => Ubicaciones.cargar(),
      mapa: () => Mapa.mostrar()
    };
    await cargadores[seccion]?.();
    if (despues) despues();
  },

  async verificarApi() {
    const punto = $("indicador-api");
    const texto = $("texto-api");
    try {
      const r = await Api.estado();
      punto.className = "punto punto-verde";
      texto.textContent = `API ${r.api} · BD ${r.base_de_datos}`;
      return true;
    } catch (e) {
      punto.className = "punto punto-rojo";
      texto.textContent = "API sin conexión";
      return false;
    }
  },

  async refrescarResumen() {
    const pares = [
      ["total-protegidas", () => Api.listarPersonas("protegidas")],
      ["total-restringidas", () => Api.listarPersonas("restringidas")],
      ["total-ordenes", () => Api.listarOrdenes()],
      ["total-zonas", () => Api.listarZonas()],
      ["total-ubicaciones", () => Api.listarUbicaciones()]
    ];
    await Promise.all(pares.map(async ([id, consulta]) => {
      try { $(id).textContent = (await consulta()).length; }
      catch (_) { $(id).textContent = "–"; }
    }));
  },

  iniciarConfiguracion() {
    $("campo-api").value = Api.obtenerBase();
    $("form-config").addEventListener("submit", async (e) => {
      e.preventDefault();
      Api.guardarBase($("campo-api").value.trim());
      const ok = await this.verificarApi();
      notificar(ok ? `Conectado a ${Api.obtenerBase()}` : `No hubo respuesta de ${Api.obtenerBase()}`,
        ok ? "exito" : "error", ok ? "Conexión correcta" : "Sin conexión");
      if (ok) this.refrescarResumen();
    });
    $("btn-api-defecto").addEventListener("click", () => {
      Api.guardarBase("");
      $("campo-api").value = Api.obtenerBase();
      $("form-config").requestSubmit();
    });
  },

  async iniciar() {
    document.querySelectorAll(".nav-item").forEach((b) =>
      b.addEventListener("click", () => this.irA(b.dataset.seccion))
    );
    $("modal-cerrar").addEventListener("click", cerrarModal);
    $("modal").addEventListener("click", (e) => { if (e.target.id === "modal") cerrarModal(); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") cerrarModal(); });

    this.iniciarConfiguracion();
    Personas.iniciar();
    Ordenes.iniciar();
    Zonas.iniciar();
    Ubicaciones.iniciar();
    Mapa.iniciar();

    const ok = await this.verificarApi();
    if (!ok) {
      notificar(`No se pudo conectar con la API en ${Api.obtenerBase()}. Inicia el backend (python run.py) o revisa la dirección en Inicio.`, "error", "Sin conexión con la API");
    }
    this.refrescarResumen();
    setInterval(() => this.verificarApi(), 20000);
  }
};

document.addEventListener("DOMContentLoaded", () => App.iniciar());
