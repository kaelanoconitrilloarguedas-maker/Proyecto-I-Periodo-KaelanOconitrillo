// 1. Control de la estrella favorito
// Alterna el estado visual y el valor del input oculto al hacer clic en el boton
function marcarFavoritoFormulario() {
    const inputOculto = document.getElementById('favorito_input');
    const boton = document.getElementById('btn-favorito-form');
    const estrella = document.getElementById('estrella-icono');
    const texto = document.getElementById('texto-favorito');

    if (!inputOculto || !boton || !estrella || !texto) return;

    if (inputOculto.value === "false") {
        // Activa favorito:
        inputOculto.value = "true";
        estrella.style.color = "#f59e0b";
        estrella.style.fontVariationSettings = "'FILL' 1";
        boton.style.borderColor = "#f59e0b";
        boton.style.backgroundColor = "#fffbeb";
        texto.textContent = "Favorito";
        texto.style.color = "#b45309";
    } else {
        // Desactiva favorito 
        inputOculto.value = "false";
        estrella.style.color = "#64748b";
        estrella.style.fontVariationSettings = "'FILL' 0";
        boton.style.borderColor = "#cbd5e1";
        boton.style.backgroundColor = "#ffffff";
        texto.textContent = "Marcar como favorito";
        texto.style.color = "#334155";
    }
}


document.addEventListener("DOMContentLoaded", function() {
    const formulario = document.getElementById('form-nuevo-contacto');
    const inputTelefono = document.getElementById('input-telefono');
    const btnAceptarExito = document.getElementById('btn-aceptar-exito');

    // 2. Mantener el + al inicio del telefono
    if (inputTelefono) {
        // Si el campo esta vacio al hacer foco, agrega el +
        inputTelefono.addEventListener('focus', function() {
            if (!this.value.startsWith('+')) {
                this.value = '+' + this.value;
            }
        });

        // Evita que el usuario borre o duplique el + al escribir
        inputTelefono.addEventListener('input', function() {
            if (!this.value.startsWith('+')) {
                this.value = '+' + this.value.replace(/\+/g, '');
            }
        });
    }

    // 3. Envio asincrono del formulario
    if (formulario) {
        formulario.addEventListener('submit', function(event) {
            event.preventDefault(); // Evita recarga de pagina

            const datos = new FormData(formulario);
            const errorBox = document.getElementById('error-formulario-mensaje');

            fetch('/agregar', { method: 'POST', body: datos })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    // Muestra el error correo o telefono duplicado arriba del form
                    errorBox.textContent = data.error;
                    errorBox.style.display = 'block';
                    errorBox.scrollIntoView({ behavior: 'smooth' });
                } else if (data.success) {
                    // Muestra el modal de exito
                    document.getElementById('modal-exito-contacto').style.display = 'flex';
                }
            })
            .catch(() => {
                errorBox.textContent = "Ocurrio un error inesperado al conectar con el servidor.";
                errorBox.style.display = 'block';
            });
        });
    }

    // 4. Boton aceptar del modal de exito
    // Redirige al inicio una vez que el usuario confirma
    if (btnAceptarExito) {
        btnAceptarExito.addEventListener('click', function() {
            window.location.href = "/principal";
        });
    }
});