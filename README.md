# Examen Final - Programación Web

## Datos del estudiante

- Nombre: Karina Aguilar Garrido
- Asignatura: Programación Web
- Institución: IPLACEX
- Evaluación: Examen final

## Descripción del proyecto

Este proyecto consiste en el desarrollo de una aplicación web utilizando Python y Flask, que permite acceder a dos ejercicios desde un menú principal.

Para el desarrollo de la interfaz se utilizó HTML y CSS, incorporando formularios, botones, validaciones y presentación de resultados.

## Tecnologías utilizadas

- Python
- Flask
- HTML5
- CSS3
- Jinja2
- PyCharm
- GitHub

## Ejercicio 1: Cálculo de compras

Este ejercicio permite calcular el total de una compra de tarros de pintura, considerando el nombre del cliente, su edad y la cantidad de tarros que desea comprar.

Cada tarro de pintura tiene un valor de $9.000.

Los descuentos se aplican según la edad del cliente:

- Menores de 18 años: sin descuento.
- Entre 18 y 30 años: 15% de descuento.
- Mayores de 30 años: 25% de descuento.

El sistema muestra el nombre del cliente, el total sin descuento, el monto del descuento y el total a pagar.

## Ejercicio 2: Inicio de sesión

Este ejercicio permite verificar el nombre y la contraseña ingresados mediante un formulario.

Se utilizan dos usuarios de prueba:

| Usuario | Contraseña | Perfil |
| --- | --- | --- |
| juan | admin | Administrador |
| pepe | user | Usuario |

Si los datos ingresados son correctos, el sistema muestra un mensaje de bienvenida según el perfil correspondiente. En caso contrario, muestra un mensaje indicando que el usuario o la contraseña son incorrectos.

## Estructura del proyecto

```text
Karina_Aguilar_Garrido_Examen/
├── main.py
├── templates/
│   ├── index.html
│   ├── ejercicio1.html
│   └── ejercicio2.html
├── static/
│   └── style.css
└── README.md
```

## Instrucciones de ejecución

1. Descargar o clonar el repositorio.
2. Abrir el proyecto en PyCharm.
3. Instalar Flask mediante la terminal:

```bash
pip install flask
```

4. Ejecutar el archivo principal:

```bash
python main.py
```

5. Abrir el navegador e ingresar a:

http://127.0.0.1:5000/

## Pruebas realizadas

### Ejercicio 1

Se realizaron pruebas considerando una compra de 10 tarros de pintura.

| Edad | Descuento | Monto del descuento | Total a pagar |
| --- | --- | --- | --- |
| 17 años | 0% | $0 | $90.000 |
| 18 años | 15% | $13.500 | $76.500 |
| 30 años | 15% | $13.500 | $76.500 |
| 31 años | 25% | $22.500 | $67.500 |

También se comprobó que el formulario impide el envío de campos obligatorios vacíos, edades negativas y cantidades de pintura inferiores a uno.

### Ejercicio 2

Se realizaron pruebas de acceso para los siguientes casos:

- Inicio de sesión como administrador.
- Inicio de sesión como usuario.
- Usuario o contraseña incorrectos.
- Envío del formulario con campos vacíos.

Las pruebas realizadas permitieron comprobar los resultados esperados en ambos ejercicios.

## Conclusión

Mediante el desarrollo de este proyecto pude aplicar los conocimientos adquiridos durante la asignatura de Programación Web, utilizando Python y Flask para procesar información, HTML para crear formularios y CSS para diseñar las interfaces.

Además, pude comprobar el funcionamiento de las condiciones, los cálculos, las validaciones y la comunicación entre los formularios y el servidor.
