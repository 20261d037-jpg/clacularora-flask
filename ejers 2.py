from flask import Flask, render_template_string, request
import math

app = Flask(__name__)

# Diseño web moderno, interactivo y responsivo en un solo archivo
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Calculadora Pro - Flask</title>
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; display: flex; justify-content: center; align-items: center; min-height: 100vh; background: linear-gradient(135deg, #1e1e2f, #111119); margin: 0; }
        .calculator { background: #22252d; padding: 25px; border-radius: 25px; box-shadow: 0 10px 30px rgba(0,0,0,0.5); width: 340px; }
        .screen { width: 100%; height: 70px; background-color: #2a2d36; border: none; border-radius: 15px; color: #ffffff; text-align: right; padding: 15px; font-size: 32px; box-sizing: border-box; margin-bottom: 20px; font-weight: bold; overflow-x: auto; }
        .grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }
        button { border: none; padding: 20px; font-size: 20px; font-weight: bold; border-radius: 16px; cursor: pointer; transition: all 0.2s ease; display: flex; justify-content: center; align-items: center; }
        button:active { transform: scale(0.95); }
        .num { background-color: #292d36; color: #ffffff; }
        .num:hover { background-color: #353942; }
        .op { background-color: #272b33; color: #26e6b4; }
        .op:hover { background-color: #313640; color: #3ff1c6; }
        .func { background-color: #272b33; color: #ff5e5e; }
        .func:hover { background-color: #313640; }
        .equal { grid-column: span 2; background: linear-gradient(135deg, #26e6b4, #00bfa5); color: #17181a; }
        .equal:hover { opacity: 0.9; }
    </style>
</head>
<body>
    <div class="calculator">
        <form method="POST">
            <!-- Pantalla de la calculadora -->
            <input type="text" class="screen" name="display" id="display" value="{{ current_value }}" readonly>
            
            <!-- Cuadrícula de botones estándar -->
            <div class="grid">
                <button type="submit" name="action" value="C" class="func">C</button>
                <button type="submit" name="action" value="sqrt" class="op">√</button>
                <button type="submit" name="action" value="pow" class="op">x²</button>
                <button type="submit" name="action" value="/" class="op">/</button>

                <button type="button" class="num" onclick="append('7')">7</button>
                <button type="button" class="num" onclick="append('8')">8</button>
                <button type="button" class="num" onclick="append('9')">9</button>
                <button type="submit" name="action" value="*" class="op">*</button>

                <button type="button" class="num" onclick="append('4')">4</button>
                <button type="button" class="num" onclick="append('5')">5</button>
                <button type="button" class="num" onclick="append('6')">6</button>
                <button type="submit" name="action" value="-" class="op">-</button>

                <button type="button" class="num" onclick="append('1')">1</button>
                <button type="button" class="num" onclick="append('2')">2</button>
                <button type="button" class="num" onclick="append('3')">3</button>
                <button type="submit" name="action" value="+" class="op">+</button>

                <button type="button" class="num" onclick="append('0')">0</button>
                <button type="button" class="num" onclick="append('.')">.</button>
                <button type="submit" name="action" value="=" class="equal">=</button>
            </div>
        </form>
    </div>

    <script>
        // Permite concatenar números y puntos en la pantalla antes de enviarlos
        function append(val) {
            const display = document.getElementById('display');
            if (display.value === "0" || display.value === "Error") {
                display.value = val;
            } else {
                display.value += val;
            }
        }
    </script>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def calculator():
    current_value = "0"
    
    if request.method == 'POST':
        # Recuperar la operación actual en pantalla y el botón presionado
        display = request.form.get('display', '0')
        action = request.form.get('action')

        if action == 'C':
            current_value = "0"
        elif action in ['+', '-', '*', '/']:
            # Añadir operador a la cadena para seguir escribiendo
            if display not in ["Error", "0"]:
                current_value = display + action
            else:
                current_value = "0" + action
        elif action == 'sqrt':
            try:
                # Calcular raíz cuadrada directa del número en pantalla
                res = math.sqrt(float(eval(display)))
                current_value = int(res) if res.is_integer() else round(res, 4)
            except:
                current_value = "Error"
        elif action == 'pow':
            try:
                # Calcular potencia al cuadrado
                res = float(eval(display)) ** 2
                current_value = int(res) if res.is_integer() else round(res, 4)
            except:
                current_value = "Error"
        elif action == '=':
            try:
                # Evaluar la operación aritmética acumulada de forma segura
                res = eval(display)
                current_value = int(res) if isinstance(res, float) and res.is_integer() else res
            except ZeroDivisionError:
                current_value = "Error"  # Evita colapso al dividir por cero
            except:
                current_value = "Error"
        else:
            current_value = display

    return render_template_string(HTML_TEMPLATE, current_value=current_value)

if __name__ == '__main__':
    app.run(debug=True)
