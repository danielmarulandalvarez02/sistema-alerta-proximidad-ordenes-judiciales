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
      this.estadoHero("punto-verde", "API conectada");
      return true;
    } catch (e) {
      punto.className = "punto punto-rojo";
      texto.textContent = "API sin conexión";
      this.estadoHero("punto-rojo", "API sin conexión");
      return false;
    }
  },

  estadoHero(clase, texto) {
    const chip = $("hero-estado");
    if (!chip) return;
    chip.querySelector(".punto").className = `punto ${clase}`;
    $("hero-estado-texto").textContent = texto;
  },

  iniciarInicio() {
    const fecha = $("hero-fecha");
    if (fecha) {
      const texto = new Date().toLocaleDateString("es-CO", { weekday: "long", year: "numeric", month: "long", day: "numeric" });
      fecha.textContent = texto.charAt(0).toUpperCase() + texto.slice(1);
    }

    const abrirPestana = (tipo) => document.querySelector(`.pestana[data-tipo="${tipo}"]`)?.click();
    const enfocar = (id) => () => { const el = $(id); if (el) { el.scrollIntoView({ behavior: "smooth", block: "center" }); el.focus(); } };

    document.querySelectorAll(".tarjeta-resumen[data-ir]").forEach((t) =>
      t.addEventListener("click", () => this.irA(t.dataset.ir, t.dataset.tipo ? () => abrirPestana(t.dataset.tipo) : null))
    );

    const acciones = {
      persona: () => this.irA("personas", enfocar("persona-identificacion")),
      orden: () => this.irA("ordenes", () => Ordenes.abrirFormulario()),
      zona: () => this.irA("zonas", enfocar("zona-nombre")),
      mapa: () => this.irA("mapa")
    };
    document.querySelectorAll("[data-accion-rapida]").forEach((b) =>
      b.addEventListener("click", () => acciones[b.dataset.accionRapida]?.())
    );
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
    this.iniciarInicio();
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
