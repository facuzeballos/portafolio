from flask import Flask
#crea una instancia de clase flask
app = Flask(__name__)
#define una ruta para la pagina de inicio
@app.route('/')

def index():
    return "Hola Mundo!, Este es mi portfolio web personal!"
#Ejecuta la aplicacion
if __name__=="__main__":
    app.run(debug=True)
from flask import Flask, render_template, request, redirect, url_for, flash
app = Flask(__name__)
app.secret_key = "dev-secret-change-in-prod" #En produccion usa variable de entorno
    #Datos de ejemplo (Luego puedo leerlos usando BD o JSON)
projects = [
    {
        "title": "Proyecto A",
        "description": "Descripción corta del Proyecto A",
        "image": "img/proj1.png",
        "url": "#"
    },
    {
        "title": "Proyecto B",
        "description": "Descripción del Proyecto B",
        "image": "img/proj2.png",
        "url": "#"
    },
    {
        "title": "Proyecto C",
        "Description": "Descripción del proecto C",
        "image": None,
        "url": "#"
    }
]
@app.route('/projects_data')
def projects_data():
    #Devuelvo todos los proyectos
    return render_template('projects.html', projects=projects_data) #Preguntar
@app.route('/about')
def about():
    return render_template('about.html')
@app.route('/projects')
def projects():
    return render_template('projects.html', projects=projects_data)
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name=request.form.get('name')
        email=request.form.get('email')
        message=request.form.get('message')
        #Aqui podría enviar un gmail, guardar en BD, etc.
        print(f"[CONTACT] {name} - {email}: {message}")
        flash("Gracias por tu mensaje!, Responderé pronto.")
        return redirect(url_for('contact'))
    return render_template('contact.html')
if __name__=="__main__":
    app.run(debug=True) #En produccion no puedo usar debug=True
    
