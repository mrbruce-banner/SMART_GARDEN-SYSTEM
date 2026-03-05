import logging

log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)

from flask import Flask, render_template, jsonify

app = Flask(__name__)

motor = False

valves = {
    "tomato": False,
    "potato": False,
    "apple": False
}

soil = {
    "tomato": 45,
    "potato": 60,
    "apple": 70
}


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/status")
def status():
    return jsonify({
        "motor": motor,
        "valves": valves,
        "soil": soil
    })


# MOTOR CONTROL (CLI uses this)
@app.route("/motor/on")
def motor_on():
    global motor
    motor = True
    return "motor on"


@app.route("/motor/off")
def motor_off():
    global motor
    motor = False
    return "motor off"


# VALVE CONTROL (WEB uses this)
@app.route("/valve/<name>/<state>")
def valve(name, state):

    if name in valves:

        if state == "open":
            valves[name] = True
        else:
            valves[name] = False

    return "ok"


if __name__ == "__main__":
    app.run()