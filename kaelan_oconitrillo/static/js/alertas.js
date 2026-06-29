// Alerta para el registro de usuario
// Si el mensaje contiene correctamente muestra exito, si no muestra error
function alertaRegistro(textoMensaje, urlLogin) {
    const esExito = textoMensaje.toLowerCase().includes("correctamente");

    Swal.fire({
        icon: esExito ? 'success' : 'error',
        title: esExito ? '¡Registro exitoso!' : 'Error de validacion',
        text: textoMensaje,
        confirmButtonColor: esExito ? '#3b82f6' : '#d93025',
        confirmButtonText: esExito ? 'Ir al Login' : 'Entendido'
    }).then((result) => {
        // Solo redirige al login si fue exitoso y el usuario confirmo
        if (result.isConfirmed && esExito) {
            window.location.href = urlLogin;
        }
    });
}

// Alerta para la pantalla de recuperar contraseña
// Detecta exito buscando la palabra contraseña en el mensaje del servidor
function alertaRecuperar(textoMensaje, urlLogin) {
    const esExito = textoMensaje.toLowerCase().includes("contrasena") || textoMensaje.toLowerCase().includes("contraseña");

    Swal.fire({
        icon: esExito ? 'success' : 'error',
        title: esExito ? '¡Exito!' : 'Hubo un problema',
        text: textoMensaje,
        confirmButtonColor: '#3b82f6',
        confirmButtonText: esExito ? 'Ir al Login' : 'Entendido'
    }).then((result) => {
        // Solo redirige al login si fue exitoso y el usuario confirmo
        if (result.isConfirmed && esExito) {
            window.location.href = urlLogin;
        }
    });
}