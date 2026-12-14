/* Zonas de protección (puntos geográficos) y configuración de distancias de alerta. */

const Zonas = {
  cache: [],

  iniciar() {
    $("form-zona").addEventListener("submit", (e) => this.registrar(e));
    $("form-distancia").addEventListener("submit", (e) => this.guardarDistancia(e));
    $("distancia-zona").addEventListener("change", () => this.mostrarDistanciaActual());
    activarBuscador("buscar-zonas", "tabla-zonas");
    $("tabla-zonas").addEventListener("click", (e) => {
      const b = e.target.closest("button[data-zona]");
      if (!b) return;
      $("distancia-zona").value = b.dataset.zona;
      this.mostrarDistanciaActual();
      $("distancia-metros").focus();
    });
  },

  async obtener() {
    this.cache = await Api.listarZonas();
    return this.cache;
  },

  async cargar() {
    const tbody = $("tabla-zonas");
    filaMensaje(tbody, 7, "Cargando…");
    this.cargarOrdenesEnSelector();
    try {
      const zonas = await this.obtener();
      const distancias = await Promise.all(zonas.map((z) => distanciaDeZona(z.id).catch(() => undefined)));
      zonas.forEach((z, i) => { z.distancia_metros = distancias[i]; });

      this.llenarSelectorZonas(zonas);
      if (!zonas.length) return filaMensaje(tbody, 7, "No hay zonas registradas.");

      tbody.innerHTML = zonas.map((z) => `
        <tr>
          <td>${esc(z.id)}</td>
          <td>${esc(z.nombre)}</td>
          <td>${esc(z.codigo_orden)}</td>
          <td>${esc(z.latitud)}</td>
          <td>${esc(z.longitud)}</td>
          <td>${z.distancia_metros == null ? '<span class="ayuda">Sin configurar</span>' : `${esc(z.distancia_metros)} m`}</td>
          <td><button class="btn btn-secundario btn-peq" data-zona="${esc(z.id)}">Distancia</button></td>
        </tr>`).join("");
      $("buscar-zonas").dispatchEvent(new Event("input"));
    } catch (e) {
      filaMensaje(tbody, 7, e.message, "celda-error");
    }
  },

  async cargarOrdenesEnSelector() {
    const select = $("zona-orden");
    try {
      const ordenes = await Ordenes.obtener();
      const previo = select.value;
      select.innerHTML = ordenes.length
        ? `<option value="">Seleccione…</option>` + ordenes.map((o) =>
            `<option value="${esc(o.id)}">${esc(o.codigo)} – ${esc(o.estado)}</option>`).join("")
        : `<option value="">No hay órdenes registradas</option>`;
      if (previo) select.value = previo;
    } catch (e) {
      select.innerHTML = `<option value="">No se pudieron cargar las órdenes</option>`;
    }
  },

  llenarSelectorZonas(zonas) {
    const select = $("distancia-zona");
    const previo = select.value;
    select.innerHTML = zonas.length
      ? `<option value="">Seleccione…</option>` + zonas.map((z) =>
          `<option value="${esc(z.id)}">${esc(z.id)} – ${esc(z.nombre)} (${esc(z.codigo_orden)})</option>`).join("")
      : `<option value="">No hay zonas registradas</option>`;
    if (previo) select.value = previo;
    this.mostrarDistanciaActual();
  },

  mostrarDistanciaActual() {
    const id = Number($("distancia-zona").value);
    const zona = this.cache.find((z) => z.id === id);
    $("distancia-actual").textContent = !zona ? "" :
      zona.distancia_metros == null ? "Esta zona aún no tiene distancia configurada."
        : `Distancia actual: ${zona.distancia_metros} m (se reemplazará).`;
  },

  async registrar(evento) {
    evento.preventDefault();
    const datos = {
      nombre: $("zona-nombre").value.trim(),
      orden_id: parseInt($("zona-orden").value, 10),
      latitud: parseFloat($("zona-latitud").value),
      longitud: parseFloat($("zona-longitud").value)
    };
    await conBoton(evento.submitter, async () => {
      try {
        const r = await Api.registrarZona(datos);
        notificar(`${r.mensaje} (ID ${r.id}).`, "exito", "Registro creado (201)");
        evento.target.reset();
        this.cargar();
        App.refrescarResumen();
        Mapa.marcarDesactualizado();
      } catch (e) {
        notificarError(e);
      }
    });
  },

  async guardarDistancia(evento) {
    evento.preventDefault();
    const zonaId = parseInt($("distancia-zona").value, 10);
    const metros = parseFloat($("distancia-metros").value);
    await conBoton(evento.submitter, async () => {
      try {
        const r = await Api.configurarDistancia(zonaId, metros);
        notificar(`${r.mensaje}: zona ${r.zona_id}, ${r.distancia_metros} m.`, "exito", "Distancia (200)");
        $("distancia-metros").value = "";
        this.cargar();
        Mapa.marcarDesactualizado();
      } catch (e) {
        notificarError(e);
      }
    });
  }
};
