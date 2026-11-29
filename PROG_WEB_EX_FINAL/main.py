from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1',  methods=['GET', 'POST'])
def calcularCompras():
    if request.method == 'POST':
        nombre = str(request.form['nombre'])
        edad  = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        if edad < 0 or cantidad <=0:
            error = "ERROR: Debe ingresar una edad válida y al menos 1 tarro de pintura"
            return render_template('ejercicio1.html', error=error)

        precio_tarro = 9000
        total_sin_descuento = precio_tarro * cantidad

        desc_15 = 0.15
        desc_25 = 0.25

        if edad < 18:
            porc_aplicado  =  0.0

        elif edad <= 30:
            porc_aplicado = desc_15

        else:
            porc_aplicado = desc_25

        monto_descuento = total_sin_descuento * porc_aplicado
        total_a_pagar = total_sin_descuento - monto_descuento

        return render_template('ejercicio1.html', nombre = nombre,
                               total_sin_descuento = total_sin_descuento,
                               monto_descuento = monto_descuento,
                               total_a_pagar = total_a_pagar)
    return render_template('ejercicio1.html')

@app.route('/ejercicio2', methods=['GET', 'POST'])
def inicioSesion():
    if request.method == 'POST':
        usuario = str(request.form['usuario'])
        contrasena = str(request.form['contrasena'])

        if usuario == 'juan' and contrasena == 'admin':
            mensaje = "Bienvenido administrador juan"

        elif usuario == 'pepe' and contrasena == 'user':
            mensaje = "Bienvenido usuario pepe"

        else:
            mensaje = 'Usuario o contraseña incorrectos'

        return render_template('ejercicio2.html', mensaje=mensaje)
    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run(debug=True)