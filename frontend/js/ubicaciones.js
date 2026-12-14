/* Ubicaciones simuladas de personas restringidas: consulta y registro. */

const Ubicaciones = {
  iniciar() {
    $("form-ubicacion").addEventListener("submit", (e) => this.registrar(e));
    $("ubicacion-fecha").value = ahoraLocal();
    activarBuscador("buscar-ubicaciones", "tabla-ubicaciones");
    $("tabla-ubicaciones").addEventListener("click", (e) => {
      const b = e.target.closest("button[data-ubicacion]");
      if (b) App.irA("mapa", () => Mapa.enfocar("ubicacion", Number(b.dataset.ubicacion)));
    });
  },

  async cargar() {
    const tbody = $("tabla-ubicaciones");
    filaMensaje(tbody, 6, "Cargando…");
    this.cargarPersonas();
    try {
      const ubicaciones = await Api.listarUbicaciones();
      if (!ubicaciones.length) return filaMensaje(tbody, 6, "No hay ubicaciones registradas.");
      tbody.innerHTML = ubicaciones.map((u) => `
        <tr>
          <td>${esc(u.id)}</td>
          <td>${esc(nombreCompleto(u.nombres, u.apellidos))} <span class="ayuda">(ID ${esc(u.persona_id)})</span></td>
          <td>${esc(u.latitud)}</td>
          <td>${esc(u.longitud)}</td>
          <td class="sin-salto">${esc(formatearFechaHora(u.fecha_hora))}</td>
          <td><button class="btn btn-secundario btn-peq" data-ubicacion="${esc(u.id)}">Ver en mapa</button></td>
        </tr>`).join("");
      $("buscar-ubicaciones").dispatchEvent(new Event("input"));
    } catch (e) {
      filaMensaje(tbody, 6, e.message, "celda-error");
    }
  },

  async cargarPersonas() {
    const select = $("ubicacion-persona");
    try {
      const personas = await Personas.obtener("restringidas");
      const previo = select.value;
      select.innerHTML = personas.length
        ? `<option value="">Seleccione…</option>` + personas.map((p) =>
            `<option value="${esc(p.id)}">${esc(p.id)} – ${esc(nombreCompleto(p.nombres, p.apellidos))}</option>`).join("")
        : `<option value="">No hay personas restringidas</option>`;
      if (previo) select.value = previo;
    } catch (e) {
      select.innerHTML = `<option value="">No se pudieron cargar las personas</option>`;
    }
  },

  async registrar(evento) {
    evento.preventDefault();
    const datos = {
      persona_id: parseInt($("ubicacion-persona").value, 10),
      latitud: parseFloat($("ubicacion-latitud").value),
      longitud: parseFloat($("ubicacion-longitud").value),
      fecha_hora: aIsoConSegundos($("ubicacion-fecha").value)
    };
    await conBoton(evento.submitter, async () => {
      try {
        const r = await Api.registrarUbicacion(datos);
        notificar(`${r.mensaje} (ID ${r.id}).`, "exito", "Registro creado (201)");
        $("ubicacion-latitud").value = "";
        $("ubicacion-longitud").value = "";
        $("ubicacion-fecha").value = ahoraLocal();
        this.cargar();
        App.refrescarResumen();
        Mapa.marcarDesactualizado();
      } catch (e) {
        notificarError(e);
      }
    });
  }
};
