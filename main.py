from flask import Flask, render_template, request

app = Flask(__name__)

# Usuarios predefinidos
USUARIOS = {
    "juan": "admin",
    "pepe": "user"
}

PRECIO_TARRO = 9000


def calcular_descuento(edad: int) -> float:
    """
    - < 18: 0%
    - 18 a 30: 15%
    - > 30: 25%
    """
    if edad < 18:
        return 0.0
    if 18 <= edad <= 30:
        return 0.15
    return 0.25


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        edad_str = request.form.get("edad", "").strip()
        tarros_str = request.form.get("tarros", "").strip()

        # Validaciones básicas
        try:
            edad = int(edad_str)
            tarros = int(tarros_str)
            if edad < 0 or tarros <= 0 or nombre == "":
                raise ValueError
        except ValueError:
            return render_template(
                "ejercicio1.html",
                error="Por favor ingresa datos válidos (nombre, edad >= 0, tarros > 0)."
            )

        total_sin_desc = tarros * PRECIO_TARRO
        descuento = calcular_descuento(edad)
        total_con_desc = int(total_sin_desc * (1 - descuento))

        return render_template(
            "resultado.html",
            titulo="Resultado Ejercicio 1",
            mensaje_principal=f"Cliente: {nombre}",
            detalle_1=f"Total sin descuento: ${total_sin_desc:,}".replace(",", "."),
            detalle_2=f"Descuento aplicado: {int(descuento * 100)}%",
            detalle_3=f"Total a pagar: ${total_con_desc:,}".replace(",", "."),
            volver_url="/"
        )

    return render_template("ejercicio1.html")


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        usuario = request.form.get("usuario", "").strip()
        password = request.form.get("password", "").strip()

        if usuario in USUARIOS and USUARIOS[usuario] == password:
            if usuario == "juan":
                msg = "Bienvenido administrador juan"
            else:
                msg = "Bienvenido usuario pepe"

            return render_template(
                "resultado.html",
                titulo="Resultado Ejercicio 2",
                mensaje_principal=msg,
                detalle_1="Acceso concedido.",
                detalle_2="",
                detalle_3="",
                volver_url="/"
            )

        return render_template(
            "ejercicio2.html",
            error="Usuario o contraseña incorrectos."
        )

    return render_template("ejercicio2.html")


if __name__ == "__main__":
    app.run(debug=True)
