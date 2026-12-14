/*
 * Mapa (SCRUM-23): muestra las ubicaciones simuladas (GET /api/ubicaciones)
 * y las zonas de protección (GET /api/zonas) con marcadores diferentes.
 * Colores: rojo = persona restringida (sus ubicaciones simuladas);
 *          verde = persona protegida (sus zonas de protección, vía la orden).
 * Las zonas se dibujan como PUNTOS, porque así las almacena el backend.
 * La persona protegida de cada zona se obtiene de GET /api/ordenes (zona.orden_id).
 */

const Mapa = {
  mapa: null,
  capaUbicaciones: null,
  capaZonas: null,
  marcadores: { ubicacion: new Map(), zona: new Map() },
  primeraCarga: true,
  desactualizado: true,
  temporizador: null,
  avisoTeselas: false,

  iniciar() {
    $("btn-actualizar-mapa").addEventListener("click", () => this.cargar(true));
    $("ver-ubicaciones").addEventListener("change", () => this.alternarCapa(this.capaUbicaciones, $("ver-ubicaciones").checked));
    $("ver-zonas").addEventListener("change", () => this.alternarCapa(this.capaZonas, $("ver-zonas").checked));
    $("auto-actualizar").addEventListener("change", (e) => this.autoActualizar(e.target.checked));
  },

  mostrarMensaje(texto) {
    const caja = $("mensaje-mapa");
    caja.textContent = texto;
    caja.classList.toggle("oculto", !texto);
  },

  crearMapa() {
    if (this.mapa) return true;
    if (typeof L === "undefined") {
      this.mostrarMensaje("No se pudo cargar la librería del mapa (Leaflet). Verifica la conexión a Internet y recarga la página.");
      return false;
    }

    this.mapa = L.map("mapa").setView(CONFIG.CENTRO_MAPA, CONFIG.ZOOM_MAPA);
    const teselas = L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
      maxZoom: 19,
      attribution: '&copy; colaboradores de <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
    }).addTo(this.mapa);

    teselas.on("tileerror", () => {
      if (this.avisoTeselas) return;
      this.avisoTeselas = true;
      notificar("No se pudieron cargar las imágenes del mapa base (¿sin Internet?). Los marcadores se siguen mostrando.", "aviso", "Mapa base");
    });

    this.capaUbicaciones = L.layerGroup().addTo(this.mapa);
    this.capaZonas = L.layerGroup().addTo(this.mapa);

    // Clic en el mapa: mostrar coordenadas y permitir usarlas en los formularios.
    this.mapa.on("click", (e) => {
      const lat = e.latlng.lat.toFixed(6);
      const lng = e.latlng.lng.toFixed(6);
      L.popup().setLatLng(e.latlng).setContent(`
        <div class="popup">
          <h3>Coordenadas seleccionadas</h3>
          <div>${lat}, ${lng}</div>
          <button class="btn btn-peq" onclick="Mapa.usarCoordenadas('zona', ${lat}, ${lng})">Usar en nueva zona</button>
          <button class="btn btn-peq" onclick="Mapa.usarCoordenadas('ubicacion', ${lat}, ${lng})">Usar en nueva ubicación</button>
        </div>`).openOn(this.mapa);
    });
    return true;
  },

  iconoUbicacion() {
    return L.divIcon({ className: "", html: '<div class="marcador-ubicacion">R</div>', iconSize: [22, 22], iconAnchor: [11, 11], popupAnchor: [0, -11] });
  },

  iconoZona() {
    return L.divIcon({ className: "", html: '<div class="marcador-zona"><span>P</span></div>', iconSize: [24, 24], iconAnchor: [12, 12], popupAnchor: [0, -14] });
  },

  popupUbicacion(u) {
    return `
      <div class="popup">
        <span class="etiqueta-tipo etiqueta-restringida">Persona restringida</span>
        <h3>Ubicación simulada #${esc(u.id)}</h3>
        <table>
          <tr><td>Persona restringida</td><td>${esc(nombreCompleto(u.nombres, u.apellidos))}</td></tr>
          <tr><td>ID persona</td><td>${esc(u.persona_id)}</td></tr>
          <tr><td>Latitud</td><td>${esc(u.latitud)}</td></tr>
          <tr><td>Longitud</td><td>${esc(u.longitud)}</td></tr>
          <tr><td>Fecha y hora</td><td>${esc(formatearFechaHora(u.fecha_hora))}</td></tr>
        </table>
      </div>`;
  },

  popupZona(z, distancia, orden) {
    const textoDistancia = distancia === undefined ? "No disponible"
      : distancia === null ? "Sin configurar" : `${distancia} m`;
    return `
      <div class="popup">
        <span class="etiqueta-tipo etiqueta-protegida">Persona protegida</span>
        <h3>Zona de protección #${esc(z.id)}</h3>
        <table>
          <tr><td>Persona protegida</td><td>${esc(orden ? nombreCompleto(orden.nombres_protegida, orden.apellidos_protegida) : "No disponible")}</td></tr>
          <tr><td>Nombre</td><td>${esc(z.nombre)}</td></tr>
          <tr><td>Orden</td><td>${esc(z.codigo_orden)} (ID ${esc(z.orden_id)})</td></tr>
          <tr><td>Latitud</td><td>${esc(z.latitud)}</td></tr>
          <tr><td>Longitud</td><td>${esc(z.longitud)}</td></tr>
          <tr><td>Distancia de alerta</td><td>${esc(textoDistancia)}</td></tr>
        </table>
        <p class="ayuda" style="margin:6px 0 0">La zona se almacena como un punto geográfico.</p>
      </div>`;
  },

  async cargar(ajustarVista = false) {
    if (!this.crearMapa()) return;
    setTimeout(() => this.mapa.invalidateSize(), 50);

    const [resUbic, resZonas, resOrdenes] = await Promise.allSettled([Api.listarUbicaciones(), Api.listarZonas(), Api.listarOrdenes()]);
    // Si falla la consulta de órdenes, las zonas se muestran igual, sin el nombre de la persona protegida.
    const ordenes = new Map(resOrdenes.status === "fulfilled" ? resOrdenes.value.map((o) => [o.id, o]) : []);
    const errores = [];

    this.capaUbicaciones.clearLayers();
    this.capaZonas.clearLayers();
    this.marcadores.ubicacion.clear();
    this.marcadores.zona.clear();
    const puntos = [];

    if (resUbic.status === "fulfilled") {
      for (const u of resUbic.value) {
        const m = L.marker([u.latitud, u.longitud], { icon: this.iconoUbicacion(), title: `Ubicación #${u.id}` })
          .bindPopup(this.popupUbicacion(u));
        m.addTo(this.capaUbicaciones);
        this.marcadores.ubicacion.set(u.id, m);
        puntos.push([u.latitud, u.longitud]);
      }
    } else {
      errores.push(`ubicaciones: ${resUbic.reason.message}`);
    }

    if (resZonas.status === "fulfilled") {
      const distancias = await Promise.all(resZonas.value.map((z) => distanciaDeZona(z.id).catch(() => undefined)));
      resZonas.value.forEach((z, i) => {
        const m = L.marker([z.latitud, z.longitud], { icon: this.iconoZona(), title: `Zona #${z.id}`, zIndexOffset: 500 })
          .bindPopup(this.popupZona(z, distancias[i], ordenes.get(z.orden_id)));
        m.addTo(this.capaZonas);
        this.marcadores.zona.set(z.id, m);
        puntos.push([z.latitud, z.longitud]);
      });
    } else {
      errores.push(`zonas: ${resZonas.reason.message}`);
    }

    this.mostrarMensaje(errores.length ? `No se pudieron cargar los datos del mapa — ${errores.join(" | ")}` : "");

    const nU = this.marcadores.ubicacion.size, nZ = this.marcadores.zona.size;
    $("resumen-mapa").textContent =
      `${nU} ubicación(es) de personas restringidas (rojo) y ${nZ} zona(s) de personas protegidas (verde). Última actualización: ${new Date().toLocaleTimeString()}. Haz clic en un marcador para ver sus datos o en el mapa para tomar coordenadas.`;

    if (puntos.length && (ajustarVista || this.primeraCarga)) {
      this.mapa.fitBounds(puntos, { padding: [40, 40], maxZoom: 16 });
    }
    if (!errores.length) this.primeraCarga = false;
    this.desactualizado = false;
  },

  alternarCapa(capa, visible) {
    if (!this.mapa || !capa) return;
    if (visible) capa.addTo(this.mapa); else this.mapa.removeLayer(capa);
  },

  autoActualizar(activo) {
    clearInterval(this.temporizador);
    if (activo) this.temporizador = setInterval(() => {
      if (App.seccionActual === "mapa") this.cargar(false);
    }, CONFIG.INTERVALO_MAPA_MS);
  },

  marcarDesactualizado() { this.desactualizado = true; },

  async mostrar() {
    // Se llama al abrir la sección Mapa: recarga para incluir registros nuevos.
    await this.cargar(false);
  },

  enfocar(tipo, id) {
    const m = this.marcadores[tipo].get(id);
    if (!m) return;
    this.mapa.setView(m.getLatLng(), 17);
    m.openPopup();
  },

  usarCoordenadas(destino, lat, lng) {
    this.mapa.closePopup();
    if (destino === "zona") {
      $("zona-latitud").value = lat;
      $("zona-longitud").value = lng;
      App.irA("zonas", () => $("zona-nombre").focus());
    } else {
      $("ubicacion-latitud").value = lat;
      $("ubicacion-longitud").value = lng;
      App.irA("ubicaciones", () => $("ubicacion-persona").focus());
    }
    notificar(`Coordenadas ${lat}, ${lng} copiadas al formulario.`, "exito");
  }
};
