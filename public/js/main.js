// main.js — interacciones mínimas, sin dependencias externas.

function alternarRegistroEnBruto() {
  const panel = document.getElementById("panel-registro");
  panel.classList.toggle("is-open");
}

function abrirModal(tipo, nombreItem, codigoItem) {
  const overlay = document.getElementById("modal-overlay");
  const titulo = document.getElementById("modal-titulo");
  const texto = document.getElementById("modal-texto");
  const registro = document.getElementById("modal-registro");

  if (tipo === "venta") {
    titulo.textContent = "Solicitud de compra enviada";
    texto.textContent =
      "Le avisamos al vendedor que querés \"" + nombreItem + "\". " +
      "Esta acción crearía un nuevo registro Operación.";
    registro.textContent =
      "Operacion(tipo_operacion='V', codigo_item_ofrecido=" + codigoItem +
      ", estado_operacion='Pendiente')";
  } else {
    titulo.textContent = "Propuesta de intercambio enviada";
    texto.textContent =
      "Le proponemos al vendedor cambiar una pieza tuya por \"" + nombreItem + "\". " +
      "Esta acción crearía un nuevo registro Operación.";
    registro.textContent =
      "Operacion(tipo_operacion='I', codigo_item_ofrecido=" + codigoItem +
      ", codigo_item_solicitado=<tu_pieza>, estado_operacion='Pendiente')";
  }
  overlay.classList.add("is-open");
}

function cerrarModal() {
  document.getElementById("modal-overlay").classList.remove("is-open");
}

document.addEventListener("keydown", function (e) {
  if (e.key === "Escape") cerrarModal();
});
