from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1 style='color:purple;'> Hello Bolarinwa! Your Flask App Docker works </h1>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)


