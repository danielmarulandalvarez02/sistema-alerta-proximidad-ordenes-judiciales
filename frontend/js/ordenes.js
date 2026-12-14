/* Órdenes judiciales simuladas: consulta, detalle, creación, actualización y cambio de estado. */

const ESTADOS_ORDEN = ["ACTIVA", "SUSPENDIDA", "VENCIDA", "FINALIZADA"];

const Ordenes = {
  cache: [],

  iniciar() {
    $("btn-nueva-orden").addEventListener("click", () => this.abrirFormulario());
    activarBuscador("buscar-ordenes", "tabla-ordenes");
    $("tabla-ordenes").addEventListener("click", (e) => {
      const boton = e.target.closest("button[data-accion]");
      if (!boton) return;
      const id = Number(boton.dataset.id);
      if (boton.dataset.accion === "ver") this.verDetalle(id);
      if (boton.dataset.accion === "editar") this.abrirFormulario(id);
      if (boton.dataset.accion === "estado") this.abrirCambioEstado(id);
    });
  },

  async obtener() {
    this.cache = await Api.listarOrdenes();
    return this.cache;
  },

  async cargar() {
    const tbody = $("tabla-ordenes");
    filaMensaje(tbody, 8, "Cargando…");
    try {
      const ordenes = await this.obtener();
      if (!ordenes.length) return filaMensaje(tbody, 8, "No hay órdenes registradas.");
      tbody.innerHTML = ordenes.map((o) => `
        <tr>
          <td>${esc(o.id)}</td>
          <td><strong>${esc(o.codigo)}</strong></td>
          <td>${esc(nombreCompleto(o.nombres_protegida, o.apellidos_protegida))}</td>
          <td>${esc(nombreCompleto(o.nombres_restringida, o.apellidos_restringida))}</td>
          <td class="sin-salto">${esc(o.fecha_inicio)}</td>
          <td class="sin-salto">${esc(o.fecha_fin)}</td>
          <td><span class="estado estado-${esc(o.estado)}">${esc(o.estado)}</span></td>
          <td class="sin-salto">
            <button class="btn btn-secundario btn-peq" data-accion="ver" data-id="${esc(o.id)}">Ver</button>
            <button class="btn btn-secundario btn-peq" data-accion="editar" data-id="${esc(o.id)}">Editar</button>
            <button class="btn btn-peq" data-accion="estado" data-id="${esc(o.id)}">Estado</button>
          </td>
        </tr>`).join("");
      $("buscar-ordenes").dispatchEvent(new Event("input"));
    } catch (e) {
      filaMensaje(tbody, 8, e.message, "celda-error");
    }
  },

  async verDetalle(id) {
    try {
      const o = await Api.obtenerOrden(id);
      abrirModal(`Orden ${o.codigo}`, `
        <table class="detalle">
          <tr><td>ID</td><td>${esc(o.id)}</td></tr>
          <tr><td>Código</td><td>${esc(o.codigo)}</td></tr>
          <tr><td>Persona protegida</td><td>${esc(nombreCompleto(o.nombres_protegida, o.apellidos_protegida))}</td></tr>
          <tr><td>Persona restringida</td><td>${esc(nombreCompleto(o.nombres_restringida, o.apellidos_restringida))}</td></tr>
          <tr><td>Fecha de inicio</td><td>${esc(o.fecha_inicio)}</td></tr>
          <tr><td>Fecha de fin</td><td>${esc(o.fecha_fin)}</td></tr>
          <tr><td>Estado</td><td><span class="estado estado-${esc(o.estado)}">${esc(o.estado)}</span></td></tr>
        </table>
        <div class="botones-modal">
          <button class="btn btn-secundario" onclick="cerrarModal()">Cerrar</button>
          <button class="btn btn-secundario" onclick="Ordenes.abrirFormulario(${Number(o.id)})">Editar</button>
          <button class="btn" onclick="Ordenes.abrirCambioEstado(${Number(o.id)})">Cambiar estado</button>
        </div>`);
    } catch (e) {
      notificarError(e);
    }
  },

  /*
   * La respuesta de GET /api/ordenes/{id} no incluye los ID de las personas,
   * solo sus nombres. Para precargar el formulario de edición se busca la persona
   * por nombre completo; si hay ambigüedad, el usuario debe seleccionarla.
   */
  buscarIdPorNombre(lista, nombres, apellidos) {
    const coincidencias = lista.filter((p) => p.nombres === nombres && p.apellidos === apellidos);
    return coincidencias.length === 1 ? coincidencias[0].id : "";
  },

  opcionesPersonas(lista, seleccionado) {
    return `<option value="">Seleccione…</option>` + lista.map((p) =>
      `<option value="${esc(p.id)}" ${String(p.id) === String(seleccionado) ? "selected" : ""}>
        ${esc(p.id)} – ${esc(nombreCompleto(p.nombres, p.apellidos))} (${esc(p.identificacion)})
      </option>`).join("");
  },

  async abrirFormulario(id = null) {
    try {
      const [protegidas, restringidas, orden] = await Promise.all([
        Personas.obtener("protegidas"),
        Personas.obtener("restringidas"),
        id ? Api.obtenerOrden(id) : Promise.resolve(null)
      ]);

      if (!protegidas.length || !restringidas.length) {
        notificar("Primero registra al menos una persona protegida y una restringida.", "aviso", "Faltan personas");
        return;
      }

      const protId = orden ? this.buscarIdPorNombre(protegidas, orden.nombres_protegida, orden.apellidos_protegida) : "";
      const restId = orden ? this.buscarIdPorNombre(restringidas, orden.nombres_restringida, orden.apellidos_restringida) : "";

      abrirModal(orden ? `Editar orden ${orden.codigo}` : "Nueva orden", `
        <form id="form-orden" class="form-vertical">
          <label>Código <input id="orden-codigo" required maxlength="40" value="${esc(orden ? orden.codigo : "")}" placeholder="Ej.: ORD-FIC-001"></label>
          <label>Persona protegida <select id="orden-protegida" required>${this.opcionesPersonas(protegidas, protId)}</select></label>
          <label>Persona restringida <select id="orden-restringida" required>${this.opcionesPersonas(restringidas, restId)}</select></label>
          <div class="fila-2">
            <label>Fecha de inicio <input id="orden-inicio" type="date" required value="${esc(orden ? orden.fecha_inicio : "")}"></label>
            <label>Fecha de fin <input id="orden-fin" type="date" required value="${esc(orden ? orden.fecha_fin : "")}"></label>
          </div>
          ${orden ? "" : `<p class="ayuda">La orden se crea con estado ACTIVA.</p>`}
          ${orden && (!protId || !restId) ? `<p class="ayuda">Verifica las personas seleccionadas: no se pudieron identificar automáticamente.</p>` : ""}
          <div class="botones-modal">
            <button type="button" class="btn btn-secundario" onclick="cerrarModal()">Cancelar</button>
            <button type="submit" class="btn">${orden ? "Guardar cambios" : "Crear orden"}</button>
          </div>
        </form>`);

      $("form-orden").addEventListener("submit", (e) => this.guardar(e, id));
    } catch (e) {
      notificarError(e);
    }
  },

  async guardar(evento, id) {
    evento.preventDefault();
    const datos = {
      codigo: $("orden-codigo").value.trim(),
      persona_protegida_id: parseInt($("orden-protegida").value, 10),
      persona_restringida_id: parseInt($("orden-restringida").value, 10),
      fecha_inicio: $("orden-inicio").value,
      fecha_fin: $("orden-fin").value
    };

    if (datos.fecha_fin < datos.fecha_inicio) {
      notificar("La fecha final no puede ser anterior a la inicial.", "error", "Datos inválidos");
      return;
    }

    await conBoton(evento.submitter, async () => {
      try {
        const r = id ? await Api.actualizarOrden(id, datos) : await Api.crearOrden(datos);
        notificar(`${r.mensaje} (${r.codigo}).`, "exito", id ? "Orden actualizada (200)" : "Orden creada (201)");
        cerrarModal();
        this.cargar();
        App.refrescarResumen();
      } catch (e) {
        notificarError(e);
      }
    });
  },

  async abrirCambioEstado(id) {
    try {
      const o = await Api.obtenerOrden(id);
      abrirModal(`Cambiar estado – ${o.codigo}`, `
        <form id="form-estado" class="form-vertical">
          <p>Estado actual: <span class="estado estado-${esc(o.estado)}">${esc(o.estado)}</span></p>
          <label>Nuevo estado
            <select id="nuevo-estado" required>
              ${ESTADOS_ORDEN.map((e) => `<option ${e === o.estado ? "selected" : ""}>${e}</option>`).join("")}
            </select>
          </label>
          <p class="ayuda">El cambio queda registrado en el historial de la orden. En esta versión no activa ni desactiva alertas automáticas.</p>
          <div class="botones-modal">
            <button type="button" class="btn btn-secundario" onclick="cerrarModal()">Cancelar</button>
            <button type="submit" class="btn">Cambiar estado</button>
          </div>
        </form>`);

      $("form-estado").addEventListener("submit", async (e) => {
        e.preventDefault();
        await conBoton(e.submitter, async () => {
          try {
            const r = await Api.cambiarEstado(id, $("nuevo-estado").value);
            const detalle = r.estado_anterior ? `${r.estado_anterior} → ${r.estado_actual}` : r.estado;
            notificar(`${r.mensaje}: ${detalle}.`, "exito", "Estado (200)");
            cerrarModal();
            this.cargar();
          } catch (err) {
            notificarError(err);
          }
        });
      });
    } catch (e) {
      notificarError(e);
    }
  }
};
