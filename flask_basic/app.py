from flask import Flask,render_template

app = Flask(__name__)

@app.route("/")
def hello_world(): # this line show html file in this pages
    return render_template('index.html')
@app.route("/product")
def product():
    return "<p>this is prodect page</p>"

if __name__=="__main__":
    app.run(debug=True) 