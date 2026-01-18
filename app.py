from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_world():
    return "Hellos,World"

@app.route("/goodbye")
def goodbye():
    return "Good Bye!A!"

@app.route("/user/<name>")
def user(name):
    return f"<h1>Hello! {name}</h1>"

if __name__ == "__main__":
    app.run(port=8000, debug=True)


