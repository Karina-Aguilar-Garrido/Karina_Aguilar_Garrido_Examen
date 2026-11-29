from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():

    if request.method == 'POST':

        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])

        subtotal = cantidad * 9000

        if edad < 18:
            descuento = 0
        elif edad <= 30:
            descuento = subtotal * 15 // 100
        else:
            descuento = subtotal * 25 // 100

        total = subtotal - descuento

        return render_template(
            'ejercicio1.html',
            nombre=nombre,
            subtotal=subtotal,
            descuento=descuento,
            total=total
        )

    return render_template('ejercicio1.html')


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():

    if request.method == 'POST':

        nombre = request.form['nombre']
        password = request.form['contrasena']

        if nombre == 'juan' and password == 'admin':
            mensaje = 'Bienvenido administrador juan'

        elif nombre == 'pepe' and password == 'user':
            mensaje = 'Bienvenido usuario pepe'

        else:
            mensaje = 'Usuario o contraseña incorrectos'

        return render_template(
            'ejercicio2.html',
            mensaje=mensaje
        )

    return render_template('ejercicio2.html')


if __name__ == '__main__':
    app.run(debug=True)