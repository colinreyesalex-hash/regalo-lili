from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# RUTA 1: Pantalla de Login (Inicio)
@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        # Convierte a minúsculas y limpia espacios automáticamente
        usuario = request.form['username'].strip().lower()
        contrasena = request.form['password'].strip()
        
        # VALIDACIÓN: Acepta "lili" y la fecha en formato corto o largo
        if usuario == "lili" and contrasena in ["27/09/24", "27/09/2024"]:
            return redirect(url_for('sorpresa'))
        else:
            error = "Usuario o contraseña incorrectos. ¡Inténtalo de nuevo, mi reina! 👑"
            
    return render_template('login.html', error=error)

# RUTA 2: Pantalla de la Sorpresa
@app.route('/sorpresa')
def sorpresa():
    return render_template('sorpresa.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)