# importacion de librerias
import os
import re
import io
from flask import Flask, render_template, request, redirect, url_for, jsonify, session, send_file
from openpyxl import Workbook

app = Flask(__name__)

# Clave secreta para que Flask pueda encriptar las sesiones de usuario de forma segura
app.secret_key = os.getenv('SECRET_KEY', 'cambia-esta-clave-en-produccion')

# ---BASE DE DATOS---
# Diccionario en memoria con los usuarios que pueden entrar al sistema
usuarios = {
    'kaelanoconitrilloarguedas@gmail.com': '12345678',
    'admin': '123'
}

# Lista de diccionarios con los contactos iniciales del sistema, se resetea si reinicias el servidor
contactos_db = [
    {
        'id': 1,
        'nombre': 'Ana Martinez',
        'correo': 'ana.martinez@gmail.com',
        'telefono': '+506 6123 4567',
        'grupo': 'Trabajo',
        'favorito': False,
        'descripcion': 'Disenadora grafica en la ciudad',
        'conectado': True
    },
    {
        'id': 2,
        'nombre': 'Carlos Rodriguez',
        'correo': 'carlos.rod@gmail.com',
        'telefono': '+506 6923 9045',
        'grupo': 'Familia',
        'favorito': False,
        'descripcion': 'Estudiante de ingenieria',
        'conectado': False
    },
    {
        'id': 3,
        'nombre': 'Jose Morales',
        'correo': 'jose.morales@gmail.com',
        'telefono': '+506 2343 9067',
        'grupo': 'Amigos',
        'favorito': False,
        'descripcion': 'Vive en San Jose centro',
        'conectado': True
    },
    {
        'id': 4,
        'nombre': 'Luis Vargas',
        'correo': 'luis.vargas@outlook.com',
        'telefono': '+506 8345 6789',
        'grupo': 'Trabajo',
        'favorito': True,
        'descripcion': 'Desarrollador de software junior',
        'conectado': True
    },
    {
        'id': 5,
        'nombre': 'Maria Alfaro',
        'correo': 'maria.alfaro@gmail.com',
        'telefono': '+506 7012 3456',
        'grupo': 'Familia',
        'favorito': False,
        'descripcion': 'Encargada de soporte tecnico',
        'conectado': False
    }
]

# --- FUNCIONES DE VALIDACION Y HELPERS ---

# Funcion de seguridad para comprobar si el usuario inicio sesion antes de entrar a una ruta
def login_requerido():
    # Si la variable usuario no existe en la sesion actual
    if 'usuario' not in session:
        # Bloquea el acceso y redirige automaticamente a la pantalla de login
        return redirect(url_for('login')) 
    
    # Si la sesion existe, retorna None, no hace nada y permite que la pagina cargue con normalidad
    return None

# Validacion para aceptar solo correos con el formato correcto
def es_correo_valido(correo):
    patron = r'^[a-zA-Z0-9_.+-]+@(gmail|outlook|hotmail|yahoo)\.com$'
    return bool(re.match(patron, correo.lower()))

# Limpia el texto del telefono, valida que tenga 8 numeros y le pone el formato +506
def validar_y_formatear_telefono(telefono_raw):
    numeros = re.sub(r'\D', '', telefono_raw) # Borra letras, espacios o guiones
    
    # Si el usuario escribio el 506 al inicio, se lo quitamos para validar los 8 digitos puros
    if len(numeros) == 11 and numeros.startswith('506'):
        numeros = numeros[3:]
        
    # Validamos que el formato tenga 8 numeros y sea un formato valido de costa rica
    if len(numeros) == 8:
        return f"+506 {numeros[:4]} {numeros[4:]}" # Retorna el formato 
    return None

# --- CONTROLADORES Y RUTAS DE FLASK ---

# Lo unico que hace es redirigir automaticamente al login
@app.route('/')
def inicio():
    return redirect(url_for('login'))

# Maneja la entrada por GET ver la pagina y POST procesar el formulario
@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        contrasena = request.form.get('contrasena')
        
        # Compara los datos ingresados contra el diccionario de usuarios
        if usuario in usuarios and usuarios[usuario] == contrasena:
            session['usuario'] = usuario # Guarda el usuario en la sesion del navegador
            return redirect(url_for('principal')) # Lo manda a la pagina principal
        else:
            error = 'Usuario o contrasena incorrectos'
            
    return render_template('login.html', error=error)

# Ruta de Registro, permite añadir nuevas cuentas al diccionario en memoria
@app.route('/registro', methods=['GET', 'POST'])
def registro():
    mensaje = None
    if request.method == 'POST':
        correo = request.form.get('correo', '').strip()
        contrasena = request.form.get('contrasena', '').strip()
        
        # Validaciones basicas de seguridad del formulario
        if not correo or not contrasena:
            mensaje = 'Por favor, rellene todos los campos.'
        elif not es_correo_valido(correo):
            mensaje = 'El formato del correo no es valido.'
        elif len(contrasena) < 8:
            mensaje = 'La contrasena debe tener minimo 8 caracteres.'
        elif correo in usuarios:
            mensaje = 'Ese correo ya existe.'
        else:
            usuarios[correo] = contrasena # Guarda el nuevo usuario en el diccionario
            mensaje = 'Cuenta creada correctamente.'
            
        return render_template('registro.html', mensaje=mensaje)
        
    return render_template('registro.html')

# Ruta para recuperar contrasena,  muestra la clave en pantalla si el correo existe
@app.route('/recuperar', methods=['GET', 'POST'])
def recuperar():
    mensaje = None
    if request.method == 'POST':
        correo = request.form.get('correo')
        if correo in usuarios:
            mensaje = f'¡Correcto! Tu contrasena es: {usuarios[correo]}'
        else:
            mensaje = 'Ese correo no esta registrado.'
    return render_template('recuperar.html', mensaje=mensaje)

# Pantalla Principal: Carga la tabla y maneja el filtro de busqueda 
@app.route('/principal')
def principal():
    # si no esta logueado lo saca de  aqui
    redireccion = login_requerido()
    if redireccion: return redireccion

    # Guarda lo que el usuario escribio en el cuadro de busqueda y lo pasa a minusculas
    busqueda = request.args.get('buscar', '').lower()

    # Si hay algo escrito en el buscador, filtramos la lista original
    if busqueda:
        contactos_filtrados = [
            c for c in contactos_db
            if busqueda in c['nombre'].lower() or busqueda in c['grupo'].lower()
        ]
    else:
        # Si no hay busqueda, mandamos todos los contactos sin filtrar
        contactos_filtrados = contactos_db

    # Carga la pagina HTML y le pasa la lista de contactos para que se muestre en pantalla
    return render_template(
        'index.html',
        contactos_filtrados=contactos_filtrados,
        pagina='inicio'
    )

# Abre la pantalla de reportes y estadisticas de la aplicacion
@app.route('/reportes')
def reportes():
    # si no ha iniciado sesion lo manda para el login
    redireccion = login_requerido()
    if redireccion: return redireccion
    
    total_contactos = len(contactos_db) # Cuenta el largo de la lista
    total_favoritos = sum(1 for c in contactos_db if c['favorito']) # Cuenta los que tienen favorito = True
    total_nuevos = sum(1 for c in contactos_db if c['id'] > 5) # Cuenta cuantos contactos nuevos se han agregado los que tienen un ID mayor a 3
    return render_template(
        'reportes.html', 
        pagina='reportes', 
        contactos=contactos_db, 
        total_contactos=total_contactos,
        total_favoritos=total_favoritos,
        total_nuevos=total_nuevos
    )

# Exportacion a Excel: Usa la libreria openpyxl para el archivo excell
@app.route('/descargar_excel')
def descargar_excel():
    redireccion = login_requerido()
    if redireccion: return redireccion
    
    wb = Workbook() # Creamos un nuevo libro de Excel en blanco
    ws = wb.active # Toma la hoja activa por
    ws.title = "Contactos" # Le cambia el nombre a la pestaña de la hoja
    
    # Escribe la primera fila con los titulos de las columnas
    ws.append(["Nombre", "Apellido", "Telefono", "Correo", "Direccion", "Categoria", "Favorito"])
    
    # Recorre la lista de contactos y formatea cada fila para el archivo Excel
    for c in contactos_db:
        # Separa el nombre completo en Nombre y Apellido usando el primer espacio que encuentre
        partes_nombre = c.get('nombre', '').strip().split(' ', 1)
        nombre = partes_nombre[0]
        apellido = partes_nombre[1] if len(partes_nombre) > 1 else ""
        
        telefono = c.get('telefono', '')
        correo = c.get('correo', '')
        direccion = c.get('descripcion', '') # Guarda el dato de 'descripcion' en la variable de la direccion
        categoria = c.get('grupo', '')      # Asigna el valor de 'grupo' a la columna de categoria
        favorito = "Si" if c.get('favorito') else "No"
        
        # Agrega la fila de datos formateada al Excel
        ws.append([nombre, apellido, telefono, correo, direccion, categoria, favorito])
    
    # Guarda el archivo temporal en memoria BytesIO para evitar escribir en el disco del servidor
    excel_stream = io.BytesIO()
    # Guarda el libro de Excel dentro de ese espacio de memoria temporal
    wb.save(excel_stream)
    excel_stream.seek(0)
    
    # Envia el archivo de Excel directamente al navegador del usuario para que se descargue
    return send_file(
        excel_stream,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name='contactos.xlsx'
    )

#  Cambia el estado favorito de un contacto usando AJAX, Fetch desde JavaScript
@app.route('/toggle_favorito/<int:id>', methods=['POST'])
def toggle_favorito(id):
    if 'usuario' not in session: return jsonify({'error': 'No autorizado'}), 401
    
    for c in contactos_db:
        if c['id'] == id:
            c['favorito'] = not c['favorito'] # Invierte el valor booleano (True -> False / False -> True)
            total = sum(1 for c in contactos_db if c['favorito']) # Recalcula el total de favoritos
            return jsonify({'nuevo_estado': c['favorito'], 'total_favoritos': total}) # Responde en JSON
            
    return jsonify({'error': 'No encontrado'}), 404

# Crear Contacto: Valida los campos y añade un nuevo diccionario a la lista
@app.route('/agregar', methods=['GET', 'POST'])
def agregar_contacto():
    redireccion = login_requerido()
    if redireccion: return redireccion
    
    if request.method == 'POST':
        nombre = request.form.get('nombre', '').strip()
        telefono = request.form.get('telefono', '').strip()
        correo = request.form.get('correo', '').strip()
        grupo = request.form.get('grupo', '').strip()
        direccion_input = request.form.get('direccion', '').strip()
        es_favorito = True if request.form.get('favorito') == 'true' else False
        
        # Validaciones  antes de guardar
        if not nombre or not telefono or not correo:
            return jsonify({'error': 'Faltan campos obligatorios.'}), 400
        if not es_correo_valido(correo):
            return jsonify({'error': 'El formato del correo no es valido.'}), 400
            
        telefono_formateado = validar_y_formatear_telefono(telefono)
        if not telefono_formateado:
            return jsonify({'error': 'El telefono debe contener exactamente 8 numeros.'}), 400
        
        # Genera el ID automatico buscando el ID mas alto que exista y sumandole 1
        nuevo_id = max(c['id'] for c in contactos_db) + 1 if contactos_db else 1
        
        nuevo_contacto = {
            'id': nuevo_id, 
            'nombre': nombre, 
            'correo': correo, 
            'telefono': telefono_formateado,
            'grupo': grupo, 
            'favorito': es_favorito, 
            'descripcion': direccion_input, # La direccion se guarda aqui para cuadrar con reportes y excel
            'conectado': True
        }
        
        contactos_db.append(nuevo_contacto)
        contactos_db.sort(key=lambda c: c['nombre'].lower()) # Mantiene la lista ordenada de la A a la Z
        return jsonify({'success': True})
        
    return render_template('agregar.html')


# Editar Contacto: Busca un contacto por su ID y actualiza sus valores en memoria
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar_contacto(id):
    redireccion = login_requerido()
    if redireccion: return redireccion
    
    # Busca el contacto en la lista cuyo ID coincida con el de la URL
    contacto = next((c for c in contactos_db if c['id'] == id), None)
    if not contacto: return "No encontrado", 404
    
    if request.method == 'POST':
        nombre_input = request.form.get('nombre', '').strip()
        telefono_input = request.form.get('telefono', '').strip()
        correo_input = request.form.get('correo', '').strip()
        direccion_input = request.form.get('direccion', '').strip()
        grupo_input = request.form.get('grupo', '').strip() # 👈 NUEVO: Captura el valor del input 'grupo'
        
        if not nombre_input or not telefono_input or not correo_input:
            return jsonify({'error': 'Faltan campos obligatorios.'}), 400
        if not es_correo_valido(correo_input):
            return jsonify({'error': 'El formato del correo no es valido.'}), 400
            
        telefono_formateado = validar_y_formatear_telefono(telefono_input)
        if not telefono_formateado:
            return jsonify({'error': 'El telefono debe contener exactamente 8 numeros.'}), 400
            
        # Modifica directamente los campos del contacto original encontrado
        contacto['nombre'] = nombre_input
        contacto['telefono'] = telefono_formateado
        contacto['correo'] = correo_input
        contacto['favorito'] = True if request.form.get('favorito') == 'true' else False
        contacto['descripcion'] = direccion_input
        contacto['grupo'] = grupo_input 
        contactos_db.sort(key=lambda c: c['nombre'].lower()) # Vuelve a ordenar por si cambio el nombre
        return jsonify({'success': True})
        
    return render_template('editar.html', contacto=contacto)

# Remueve un contacto de la lista usando su ID
@app.route('/eliminar/<int:id>', methods=['POST'])
def eliminar_contacto(id):
    if 'usuario' not in session: return jsonify({'error': 'No'}), 401
    
    contacto = next((c for c in contactos_db if c['id'] == id), None)
    if contacto:
        contactos_db.remove(contacto) # Quita el diccionario completo de la lista
        return jsonify({"success": True})
        
    return jsonify({"success": False}), 404

# Vista de detalle: Carga la ficha tecnica o perfil de un solo contacto
@app.route('/contacto/<int:id>')
def ver_contacto(id):
    redireccion = login_requerido()
    if redireccion: return redireccion
    
    contacto = next((c for c in contactos_db if c['id'] == id), None)
    if not contacto:
        return "Contacto no encontrado", 404
        
    return render_template('detalle_contacto.html', c=contacto)

#Enciende el servidor local en modo debug
if __name__ == '__main__':
    app.run(debug=True)