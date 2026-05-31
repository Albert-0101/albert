from flask import render_template, Flask
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

@app.errorhandler(404)
def page_not_found(error):
    return render_template('404.html'), 404

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/experience')
def experience():
    return render_template("experience.html")

@app.route('/certificates')
def certificates():
    return render_template("certificates.html")



if __name__ == '__main__':
    app.run(debug=True)