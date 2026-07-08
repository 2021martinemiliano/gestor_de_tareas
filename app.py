from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
# Clave secreta necesaria para usar session
app.secret_key = 'clave_secreta_gestor_tareas'

# REQUISITO: Función con parámetros y return (Adaptación de tus funciones originales)
def modificar_tareas(lista_tareas, accion, numero=None, nombre=None):
    """
    Función centralizada que modifica la lista de tareas según la acción.
    Retorna True si la operación fue exitosa, False en caso contrario.
    """
    if accion == "agregar" and nombre:
        nueva_tarea = {"nombre": nombre, "completada": False}
        lista_tareas.append(nueva_tarea)  # REQUISITO: Operación de lista (append)
        return True
        
    elif accion == "completar" and numero is not None:
        if 1 <= numero <= len(lista_tareas):  # REQUISITO: Operación len() y Condicional
            lista_tareas[numero - 1]["completada"] = True
            return True
            
    elif accion == "eliminar" and numero is not None:
        if 1 <= numero <= len(lista_tareas):
            lista_tareas.pop(numero - 1)  # REQUISITO: Operación de lista (pop)
            return True
            
    return False

# Ruta principal: Reemplaza a tu opción "2" del menú (mostrar_tareas)
@app.route('/')
def index():
    # Inicializamos la lista vacía en la sesión si no existe
    if 'tareas' not in session:
        session['tareas'] = []
    
    # Pasamos la lista al HTML
    return render_template('index.html', tareas=session['tareas'])

# Ruta para agregar: Reemplaza a tu opción "1" del menú
@app.route('/agregar', methods=['POST'])
def agregar():
    nombre_tarea = request.form.get('nombre_tarea') # REQUISITO: Flask recibe los datos con request.form
    tareas_actuales = session.get('tareas', [])
    
    modificar_tareas(tareas_actuales, "agregar", nombre=nombre_tarea)
    session['tareas'] = tareas_actuales # Guardamos los cambios
    
    return redirect(url_for('index'))

# Ruta para completar: Reemplaza a tu opción "3" del menú
@app.route('/completar/<int:num>')
def completar(num):
    tareas_actuales = session.get('tareas', [])
    modificar_tareas(tareas_actuales, "completar", numero=num)
    session['tareas'] = tareas_actuales
    return redirect(url_for('index'))

# Ruta para eliminar: Reemplaza a tu opción "5" del menú
@app.route('/eliminar/<int:num>')
def eliminar(num):
    tareas_actuales = session.get('tareas', [])
    modificar_tareas(tareas_actuales, "eliminar", numero=num)
    session['tareas'] = tareas_actuales
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)