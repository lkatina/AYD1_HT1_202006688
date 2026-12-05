from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({
        "nombre": "Karla Ernestina González Polanco",
        "album_favorito": "Nevermind - Nirvana"
    })

if __name__ == "__main__":
    app.run(port=5000)