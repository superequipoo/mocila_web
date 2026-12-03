from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    render_template_string
)

import sqlite3

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from functools import wraps


# =====================================
# CONFIGURACIÓN DE FLASK
# =====================================

app = Flask(__name__)

app.secret_key = "cambia_esta_clave_por_una_clave_secreta"


# Nombre de la base de datos
DATABASE = "usuarios.db"


# =====================================
# CONEXIÓN CON SQLITE
# =====================================

def conectar_db():

    conexion = sqlite3.connect(DATABASE)

    conexion.row_factory = sqlite3.Row

    return conexion


# =====================================
# CREAR TABLA DE USUARIOS
# =====================================

def crear_tabla():

    conexion = conectar_db()

    conexion.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            nombre TEXT NOT NULL,

            correo TEXT NOT NULL UNIQUE,

            password TEXT NOT NULL

        )
    """)

    conexion.commit()

    conexion.close()


# =====================================
# PROTEGER RUTAS
# =====================================

def login_requerido(funcion):

    @wraps(funcion)
    def verificar(*args, **kwargs):

        if "usuario_id" not in session:

            flash("Primero debes iniciar sesión.")

            return redirect(url_for("login"))

        return funcion(*args, **kwargs)

    return verificar


# =====================================
# PÁGINA PRINCIPAL
# =====================================

@app.route("/")
def inicio():

    # Si ya inició sesión, entrar al panel
    if "usuario_id" in session:

        return redirect(url_for("panel"))

    return render_template("index.html")


# =====================================
# REGISTRO DE USUARIOS
# =====================================

@app.route("/registro", methods=["GET", "POST"])
def registro():

    if "usuario_id" in session:

        return redirect(url_for("panel"))

    if request.method == "POST":

        nombre = request.form.get("nombre", "").strip()

        correo = request.form.get("correo", "").strip().lower()

        password = request.form.get("password", "")

        confirmar = request.form.get("confirmar_password", "")


        # Comprobar campos
        if not nombre or not correo or not password:

            flash("Todos los campos son obligatorios.")

            return redirect(url_for("registro"))


        # Comprobar longitud de contraseña
        if len(password) < 8:

            flash("La contraseña debe tener al menos 8 caracteres.")

            return redirect(url_for("registro"))


        # Confirmar contraseña
        if password != confirmar:

            flash("Las contraseñas no coinciden.")

            return redirect(url_for("registro"))


        # Cifrar contraseña
        password_segura = generate_password_hash(password)


        conexion = conectar_db()

        try:

            conexion.execute("""

                INSERT INTO usuarios (nombre, correo, password)

                VALUES (?, ?, ?)

            """, (nombre, correo, password_segura))

            conexion.commit()

            flash("¡Tu cuenta se creó correctamente! Ahora inicia sesión.")

            return redirect(url_for("login"))


        except sqlite3.IntegrityError:

            flash("Este correo electrónico ya está registrado.")

            return redirect(url_for("registro"))


        finally:

            conexion.close()


    return render_template("registro.html")


# =====================================
# INICIAR SESIÓN
# =====================================


@app.route("/login", methods=["GET", "POST"])
def login():

    # Si ya inició sesión, enviarlo directamente al panel
    if session.get("usuario_id"):
        return redirect(url_for("panel"))

    if request.method == "POST":

        correo = request.form["correo"].strip().lower()
        password = request.form["password"]

        conexion = conectar_db()
        usuario = conexion.execute(
            "SELECT * FROM usuarios WHERE correo = ?",
            (correo,)
        ).fetchone()
        conexion.close()

        if usuario and check_password_hash(usuario["password"], password):

            session["usuario_id"] = usuario["id"]
            session["usuario_nombre"] = usuario["nombre"]
            session["usuario_correo"] = usuario["correo"]

            return redirect(url_for("panel"))

        flash("Correo o contraseña incorrectos.")

    return render_template("login.html")

# =====================================
# PANEL DEL ESTUDIANTE
# =====================================

@app.route("/panel")
@login_requerido
def panel():
    return render_template("panel.html")
    


@app.route('/lengua')
@login_requerido
def lengua():
    return render_template('lengua.html')


@app.route("/lengua_1parcial")
def lengua_1parcial():
    return render_template('lengua_1parcial.html')

@app.route("/comprencion_1parcial")
def comprencion_1parcial():
    return render_template('comprencion_1parcial.html')

@app.route("/tiposlectura")
def tiposlectura():
    return render_template('tiposlectura.html')

@app.route("/fantasia")
def fantasia():
    return render_template('fantasia.html')

@app.route("/misterio")
def misterio():
    return render_template('misterio.html')

@app.route("/terror")
def terror():
    return render_template('terror.html')

@app.route("/aventura")
def aventura():
    return render_template('aventura.html')

@app.route("/ejercicios_comprension")
def ejercicios_comprension():
    return render_template('ejercicios_comprension.html')

@app.route("/ejercicios_gramatica")
def ejercicios_gramatica():
    return render_template('ejercicios_gramatica.html')

@app.route("/gramatica_sujeto_predicado")
def gramatica_sujeto_predicado():
    return render_template('gramatica_sujeto_predicado.html')

@app.route("/gramatica_objeto")
def gramatica_objeto():
    return render_template('gramatica_objeto.html')

@app.route("/gramatica_categorias")
def gramatica_categorias():
    return render_template('gramatica_categorias.html')

@app.route("/gramatica_oracion")
def gramatica_oracion():
    return render_template('gramatica_oracion.html')

@app.route("/ejercicios_lengua")
def ejercicios_lengua():
    return render_template('ejercicios_lengua.html')

@app.route("/ejercicios_ortografia")
def ejercicios_ortografia():
    return render_template('ejercicios_ortografia.html')

@app.route("/ejercicios_redaccion")
def ejercicios_redaccion():
    return render_template('ejercicios_redaccion.html')

@app.route("/ejercicios_literatura")
def ejercicios_literatura():
    return render_template('ejercicios_literatura.html')

@app.route("/sopa_letras")
def sopa_letras():
    return render_template('sopa_letras.html')

@app.route("/ahorcado")
def ahorcado():
    return render_template('ahorcado.html')

@app.route("/lengua_2parcial")
def lengua_2parcial():
    return render_template('lengua_2parcial.html')

@app.route("/lengua_3parcial")
def lengua_3parcial():
    return render_template('lengua_3parcial.html')

@app.route("/español_1año")
def español_1año():
    return render_template('español_1año.html')

@app.route("/español_2año")
def español_2año():
    return render_template('español_2año.html')

@app.route("/español_3año")
def español_3año():
    return render_template('español_3año.html')




















@app.route("/matematicas")
@login_requerido
def matematicas():
    return render_template('matematicas.html')

@app.route("/matematicas_1parcial")
def matematicas_1parcial():
    return render_template('matematicas_1parcial.html')

@app.route("/numeros_operaciones")
def numeros_operaciones():
    return render_template('numeros_operaciones.html')

@app.route("/desafio_algebra_pitagoras")
def desafio_algebra_pitagoras():
    return render_template('desafio_algebra_pitagoras.html')

@app.route("/geometria")
def geometria():
    return render_template('geometria.html')

@app.route("/mini_leccion")
def mini_leccion():
    return render_template('mini_leccion.html')

@app.route("/funciones_y_graficas")
def funciones_y_graficas():
    return render_template('funciones_y_graficas.html')

@app.route("/estadistica_y_probabilidad")
def estadistica_y_probabilidad():
    return render_template('estadistica_y_probabilidad.html')

@app.route("/calculo")
def calculo():
    return render_template('calculo.html')

@app.route("/formulas")
def formulas():
    return render_template('formulas.html')

@app.route("/practica")
def practica():
    return render_template('practica.html')

@app.route("/desafio_numerico")
def desafio_numerico():
    return render_template('desafio_numerico.html')

@app.route("/desafio_logica")
def desafio_logica():
    return render_template('desafio_logica.html')
    
@app.route("/quiz_matematicas")
def quiz_matematicas():
    return render_template('quiz_matematicas.html')

#############################################

@app.route("/matematicas_2parcial")
def matematicas_2parcial():
    return render_template('matematicas_2parcial.html')

@app.route("/Geometria_2")
def Geometria_2():
    return render_template('Geometria_2.html')

@app.route("/Algebra_2")
def Algebra_2():
    return render_template('Algebra_2.html')

@app.route("/datos_razonamiento")
def datos_razonamiento():
    return render_template('datos_razonamiento.html')

@app.route("/figuras_relaciones")
def figuras_relaciones():
    return render_template('figuras_relaciones.html')

@app.route("/funciones_graficas")
def funciones_graficas():
    return render_template('funciones_graficas.html')
####################################################

@app.route("/matematicas_3parcial")
def matematicas_3parcial():
    return render_template('matematicas_3parcial.html')

@app.route("/funciones")
def funciones():
    return render_template('funciones.html')

@app.route("/Expresiones")
def Expresiones():
    return render_template('Expresiones.html')

@app.route("/Graficas")
def Graficas():
    return render_template('Graficas.html')

######################################################
@app.route("/matematicas_1año")
def matematicas_1año():
    return render_template('matematicas_1año.html')

@app.route("/numeros_secundaria")
def numeros_secundaria():
    return render_template('numeros_secundaria.html')

@app.route("/patrones_secundaria")
def patrones_secundaria():
    return render_template('patrones_secundaria.html')

@app.route("/formas_medidas")
def formas_medidas():
    return render_template('formas_medidas.html')

@app.route("/patron_secreto")
def patron_secreto():
    return render_template('patron_secreto.html')
############################################
@app.route("/matematicas_2año")
def matematicas_2año():
    return render_template('matematicas_2año.html')

@app.route("/calcular_estrategia")
def calcular_estrategia():
    return render_template('calcular_estrategia.html')

@app.route("/algebra_secundaria")
def algebra_secundaria():
    return render_template('algebra_secundaria.html')

@app.route("/geometria_secundaria")
def geometria_secundaria():
    return render_template('geometria_secundaria.html')

@app.route("/relaciones")
def relaciones():
    return render_template('relaciones.html')
##################################################
@app.route("/matematicas_3año")
def matematicas_3año():
    return render_template('matematicas_3año.html')

@app.route("/algebra_2sec")
def algebra_2sec():
    return render_template('algebra_2sec.html')

@app.route("/funciones_2sec")
def funciones_2sec():
    return render_template('funciones_2sec.html')

@app.route("/datos_azar")
def datos_azar():
    return render_template('datos_azar.html')

@app.route("/relacion_cuadratica")
def relacion_cuadratica():
    return render_template('relacion_cuadratica.html')
#------------------------------------------


@app.after_request
def evitar_cache(respuesta):

    respuesta.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    respuesta.headers["Pragma"] = "no-cache"
    respuesta.headers["Expires"] = "0"

    return respuesta


#------------------------------------------

# =====================================
# CERRAR SESIÓN
# =====================================

@app.route("/logout")
def logout():

    session.clear()

    flash("Has cerrado sesión correctamente.")

    return redirect(url_for("inicio"))


# =====================================
# EJECUTAR APLICACIÓN
# =====================================

if __name__ == "__main__":

    crear_tabla()

    app.run(debug=True)