INSTRUCCIONES DE EJECUCION - GESTOR DE CONTACTOS

Este proyecto es una aplicacion web desarrollada con Flask para la 
gestion y control de contactos permitiendo busquedas reportes en 
tiempo real y exportacion de datos a Excel

--- REQUISITOS PREVIOS ---

Asegurate de tener Python instalado en tu sistema  para verificarlo
puedes abrir la terminal o consola y ejecutar.
python --version

--- INSTALACION DE LIBRERIAS ---

Para poder correr el proyecto correctamente, es necesario instalar 
las siguientes librerias mediante la consola de comandos (pip):

1. Instalar flask Framework web:
   pip install flask

2. Instalar Openpyxl manejo y creacion de archivos Excel:
   pip install openpyxl

--- COMO CORRER LA APLICACION ---

1. Abre la terminal o consola de comandos.
2. Navega hasta la ubicacion de esta carpeta descomprimida.
3. Ejecuta el archivo principal del servidor con el comando:
   python app.py
4. El servidor se encendera localmente. Abre tu navegador web e 
   ingresa a la siguiente direccion:
   http://127.0.0.1:5000/

--- DATOS DE ACCESO DE PRUEBA ---

Para ingresar al sistema puedes utilizar cualquiera de estas cuentas:
- Correo: kaelanoconitrilloarguedas@gmail.com | Contrasena: 12345678
- Usuario: admin | Contrasena: 123

--- INFORMACION DE LOS CONTACTOS DE PRUEBA ---

El sistema viene preconfigurado con 5 contactos de prueba cargados 
directamente en el codigo fuente para facilitar la revision del proyecto 
IDs del 1 al 5.

Debido a esto en la pantalla de reportes y estadisticas
- El "Total de contactos" mostrara: 5
- Los "Contactos nuevos" mostraran: 0

El contador de contactos nuevos esta diseñado para iniciar en 0 y 
solo sumara de forma dinamica si usted agrega contactos adicionales 
desde la opcion "Agregar contacto" en la interfaz web de la aplicacion.
