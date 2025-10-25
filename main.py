import flask
from flask import request

app = flask.Flask(__name__)


@app.route('/')
def menue():
    if request.method == 'GET':
        return flask.render_template('Main_menue.html')


@app.route('/option', methods=["GET", "POST"])
def option():
    if request.method == "POST":
        return flask.render_template("option_generetion.html")


@app.route('/generate', methods=["GET", "POST"])
def genereation():
    return 'Correct'


if __name__ == '__main__':
    app.run(debug=True)