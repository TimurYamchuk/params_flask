from flask import Flask, request, render_template
import os

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/params")
def params():
    type_param = request.args.get("type")
    data = {}

    if type_param == "env":
        for key, value in os.environ.items():
            data[key] = value

    elif type_param == "headers":
        for key, value in request.headers.items():
            data[key] = value

    elif type_param == "query":
        for key, value in request.args.items():
            if key != "type":
                data[key] = value

    else:
        message = "Невідомий параметр type. Використайте env / headers / query."
        return render_template("params.html", data={}, message=message)

    return render_template("params.html", data=data, message=None)


@app.route("/FakeController/Index")
def fake_controller():
    return "Цей контролер не існує у Flask, але маршрут є. У MVC дав би 404."


@app.route("/Home/FakeMethod")
def fake_method():
    return "Метод не існує у MVC-подібній структурі. У Flask маршрут має існувати, інакше був би 404."


if __name__ == "__main__":
    app.run(debug=True)
