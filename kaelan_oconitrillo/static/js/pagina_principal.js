// ── TOGGLE FAVORITO ──────────────────────────────────────────────
// Marca o desmarca un contacto como favorito desde el boton de estrella
window.toggleFavorite = function (btn) {

    const contactId = btn.dataset.id;

    fetch(`/toggle_favorito/${contactId}`, { method: 'POST' })
    .then(response => {
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        return response.json();
    })
    .then(data => {
        // Agrega o quita segun el nuevo estado
        if (data.nuevo_estado === true) {
            btn.classList.add('active');
        } else {
            btn.classList.remove('active');
        }

        // Si el contador de reportes esta visible, lo actualiza en vivo
        const contador = document.getElementById('contador-favoritos');
        if (contador) contador.textContent = data.total_favoritos;
    })
    .catch(error => {
        console.error('toggleFavorite fallo:', error);
        alert('Error al actualizar favorito');
    });
};


// ── MODAL DE ELIMINAR ─────────────────────────────────────────────
let contactoAEliminar = null;

// Abre el modal y guarda el ID del contacto a borrar
window.abrirModalEliminar = function(id) {
    contactoAEliminar = id;
    document.getElementById('modal-confirmar-eliminar').style.display = 'flex';
};

window.cerrarModalEliminar = function() {
    document.getElementById('modal-confirmar-eliminar').style.display = 'none';
};

// Cuando el usuario confirma el borrado
document.getElementById('btn-confirmar-borrar-ejecutar').addEventListener('click', function() {
    if (contactoAEliminar) {
        const btn = document.getElementById('btn-confirmar-borrar-ejecutar');
        btn.textContent = "Eliminando...";
        btn.disabled = true; // Evita doble clic

        fetch(`/eliminar/${contactoAEliminar}`, { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                setTimeout(() => { window.location.href = '/principal'; }, 1000); // Pausa de 1s antes de redirigir
            } else {
                btn.textContent = "Eliminar";
                btn.disabled = false;
                alert("Error al eliminar.");
            }
        });
    }
});


// ── VER DETALLE ───────────────────────────────────────────────────
// Redirige a la pagina de informacion del contacto
window.mostrarInfo = function(id) {
    window.location.href = `/contacto/${id}`;
};