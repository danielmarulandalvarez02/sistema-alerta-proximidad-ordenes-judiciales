/* Utilidades de interfaz: escape de HTML, notificaciones, modal y tablas. */

const $ = (id) => document.getElementById(id);

function esc(valor) {
  return String(valor ?? "").replace(/[&<>"']/g, (c) => (
    { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]
  ));
}

const TITULOS_HTTP = {
  0: "Sin conexión con la API",
  400: "Datos inválidos o incompletos (400)",
  404: "Recurso no encontrado (404)",
  409: "Registro duplicado (409)",
  500: "Error interno del servidor (500)"
};

function notificar(mensaje, tipo = "exito", titulo = "") {
  const toast = document.createElement("div");
  toast.className = `toast ${tipo === "exito" ? "" : tipo}`;
  toast.innerHTML = (titulo ? `<strong>${esc(titulo)}</strong>` : "") + esc(mensaje);
  $("notificaciones").appendChild(toast);
  setTimeout(() => toast.remove(), tipo === "error" ? 7000 : 4000);
}

function notificarError(error) {
  if (error instanceof ApiError) {
    notificar(error.message, "error", TITULOS_HTTP[error.estado] || `Error HTTP ${error.estado}`);
  } else {
    console.error(error);
    notificar(error.message || String(error), "error", "Error inesperado");
  }
}

/* Ejecuta una acción deshabilitando el botón mientras termina. */
async function conBoton(boton, accion) {
  if (boton) boton.disabled = true;
  try { return await accion(); }
  finally { if (boton) boton.disabled = false; }
}

function abrirModal(titulo, html) {
  $("modal-titulo").textContent = titulo;
  $("modal-cuerpo").innerHTML = html;
  $("modal").classList.remove("oculto");
}

function cerrarModal() {
  $("modal").classList.add("oculto");
  $("modal-cuerpo").innerHTML = "";
}

function filaMensaje(tbody, columnas, texto, clase = "vacio") {
  tbody.innerHTML = `<tr><td colspan="${columnas}" class="${clase}">${esc(texto)}</td></tr>`;
}

/* Filtro de texto simple para las tablas (en el navegador). */
function activarBuscador(inputId, tbodyId) {
  $(inputId).addEventListener("input", (e) => {
    const texto = e.target.value.trim().toLowerCase();
    for (const fila of $(tbodyId).rows) {
      if (fila.cells.length === 1) continue;
      fila.style.display = fila.textContent.toLowerCase().includes(texto) ? "" : "none";
    }
  });
}

function formatearFechaHora(iso) {
  if (!iso) return "";
  return String(iso).replace("T", " ");
}

function nombreCompleto(nombres, apellidos) {
  return `${nombres ?? ""} ${apellidos ?? ""}`.trim();
}

/* Valor para <input type="datetime-local"> con la hora actual. */
function ahoraLocal() {
  const d = new Date();
  d.setMinutes(d.getMinutes() - d.getTimezoneOffset());
  return d.toISOString().slice(0, 19);
}

/* Convierte el valor de datetime-local a ISO 8601 con segundos (AAAA-MM-DDTHH:MM:SS). */
function aIsoConSegundos(valor) {
  return valor.length === 16 ? `${valor}:00` : valor;
}
