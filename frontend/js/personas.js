/* Personas protegidas y restringidas: consulta y registro. */

const Personas = {
  tipoActual: "protegidas",
  cache: { protegidas: [], restringidas: [] },

  iniciar() {
    document.querySelectorAll(".pestana").forEach((b) =>
      b.addEventListener("click", () => this.cambiarTipo(b.dataset.tipo))
    );
    $("persona-tipo").addEventListener("change", (e) => this.cambiarTipo(e.target.value));
    $("form-persona").addEventListener("submit", (e) => this.registrar(e));
    activarBuscador("buscar-personas", "tabla-personas");
  },

  cambiarTipo(tipo) {
    this.tipoActual = tipo;
    document.querySelectorAll(".pestana").forEach((b) => b.classList.toggle("activa", b.dataset.tipo === tipo));
    $("persona-tipo").value = tipo;
    const etiqueta = tipo === "protegidas" ? "protegida" : "restringida";
    $("titulo-lista-personas").textContent = `Personas ${tipo}`;
    $("titulo-form-personas").textContent = `Registrar persona ${etiqueta}`;
    this.cargar();
  },

  async obtener(tipo) {
    this.cache[tipo] = await Api.listarPersonas(tipo);
    return this.cache[tipo];
  },

  async cargar() {
    const tbody = $("tabla-personas");
    const tipo = this.tipoActual;
    filaMensaje(tbody, 4, "Cargando…");
    try {
      const personas = await this.obtener(tipo);
      if (tipo !== this.tipoActual) return; // el usuario cambió de pestaña
      if (!personas.length) return filaMensaje(tbody, 4, "No hay personas registradas.");
      tbody.innerHTML = personas.map((p) => `
        <tr>
          <td>${esc(p.id)}</td>
          <td>${esc(p.identificacion)}</td>
          <td>${esc(p.nombres)}</td>
          <td>${esc(p.apellidos)}</td>
        </tr>`).join("");
      $("buscar-personas").dispatchEvent(new Event("input"));
    } catch (e) {
      filaMensaje(tbody, 4, e.message, "celda-error");
    }
  },

  async registrar(evento) {
    evento.preventDefault();
    const tipo = $("persona-tipo").value;
    const datos = {
      identificacion: $("persona-identificacion").value.trim(),
      nombres: $("persona-nombres").value.trim(),
      apellidos: $("persona-apellidos").value.trim()
    };
    await conBoton(evento.submitter, async () => {
      try {
        const r = await Api.registrarPersona(tipo, datos);
        notificar(`${r.mensaje} (ID ${r.id}).`, "exito", "Registro creado (201)");
        evento.target.reset();
        $("persona-tipo").value = tipo;
        if (tipo !== this.tipoActual) this.cambiarTipo(tipo); else this.cargar();
        App.refrescarResumen();
      } catch (e) {
        notificarError(e);
      }
    });
  }
};
