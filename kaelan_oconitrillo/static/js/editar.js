// Espera a que todo el HTML este cargado antes de ejecutar el codigo
document.addEventListener("DOMContentLoaded", function() {

    const formulario = document.getElementById('formulario-editar');
    const cajaError = document.getElementById('error-mensaje');
    const favoritoInput = document.getElementById('favorito-input');
    const btnFavorito = document.getElementById('btn-favorito');
    const btnTexto = document.getElementById('btn-favorito-texto');
    const inputTelefono = document.getElementById('input-telefono');

    const modalConfirmar = document.getElementById('modal-confirmar-actualizar');
    const modalExito = document.getElementById('modal-exito-actualizar');

    const btnCancelarModal = document.getElementById('btn-modal-cancelar');
    const btnActualizarModal = document.getElementById('btn-modal-actualizar');
    const btnAceptarExito = document.getElementById('btn-modal-aceptar');

    // Alterna el estado de favorito al hacer clic en el boton
    if (btnFavorito) {
        btnFavorito.addEventListener('click', function() {
            const esFav = favoritoInput.value === 'true';

            if (esFav) {
                favoritoInput.value = 'false';
                btnFavorito.classList.remove('activo');
                btnTexto.textContent = 'Marcar como favorito';
            } else {
                favoritoInput.value = 'true';
                btnFavorito.classList.add('activo');
                btnTexto.textContent = 'Favorito';
            }
        });
    }

    // Evita que el usuario borre o duplique el + al escribir
    if (inputTelefono) {
        inputTelefono.addEventListener('input', function() {
            if (!this.value.startsWith('+')) {
                this.value = '+' + this.value.replace(/\+/g, '');
            }
        });
    }

    // Al guardar muestra el modal de confirmacion antes de enviar
    if (formulario) {
        formulario.addEventListener('submit', function(e) {
            e.preventDefault();
            if (modalConfirmar) modalConfirmar.style.display = 'flex';
        });
    }

    // Cierra el modal si el usuario cancela
    if (btnCancelarModal) {
        btnCancelarModal.addEventListener('click', function() {
            if (modalConfirmar) modalConfirmar.style.display = 'none';
        });
    }

    // Envia los datos al servidor cuando el usuario confirma
    if (btnActualizarModal) {
        btnActualizarModal.addEventListener('click', function() {
            const datosFormulario = new FormData(formulario);

            fetch(window.location.pathname, { method: 'POST', body: datosFormulario })
            .then(respuesta => {
                if (!respuesta.ok) return respuesta.json().then(error => { throw error; });
                return respuesta.json();
            })
            .then(data => {
                // Si todo salio bien muestra el modal de exito
                if (data.success) {
                    if (modalConfirmar) modalConfirmar.style.display = 'none';
                    if (modalExito) modalExito.style.display = 'flex';
                }
            })
            .catch(error => {
                // Si hay error lo muestra arriba del formulario
                if (modalConfirmar) modalConfirmar.style.display = 'none';
                if (cajaError) {
                    cajaError.textContent = error.error || "Ocurrio un error inesperado al guardar.";
                    cajaError.style.display = 'block';
                }
                window.scrollTo(0, 0);
            });
        });
    }

    // Redirige al inicio cuando el usuario acepta el mensaje de exito
    if (btnAceptarExito) {
        btnAceptarExito.addEventListener('click', function() {
            window.location.href = '/principal';
        });
    }

});
