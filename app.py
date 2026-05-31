from flask import render_template, Flask
app = Flask(__name__)

@app.errorhandler(404)
def pageNotFound():
    return render_template("404.html")

@app.errorhandler(500)
def internalServerError():
    return render_template("404.html")


@app.route('/')
def home():
    return render_template("index.html")

@app.route('/experience')
def experience():
    return render_template("experience.html")

if __name__ == '__main__':
    app.run(debug=True)