# import flast module
from flask import Flask

# instance of flask application
app = Flask(__name__)

# home route that returns below text when root url is accessed
@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"
@app.route("/abc")
def abc():
    return "my name is yawar"
@app.route("/click")
def adnan():
    return "my name is adnan"
if __name__ =='__main__':
    app.run(debug=True)
    
# import flask module
from flask import Flask

# instance of flask application
app = Flask(__name__)

# home route
@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.route("/abc")
def abc():
    return "my name is yawar"

@app.route("/click")
def adnan():
    return "my name is adnan"

if __name__ == "__main__":
    app.run(debug=True)