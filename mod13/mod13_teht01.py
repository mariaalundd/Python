from flask import Flask, jsonify

app = Flask(__name__)


# Alkuluku check
def onko_alkuluku(luku):

    if luku < 2:
        return False

    for i in range(2, int(luku ** 0.5) + 1):
        if luku % i == 0:
            return False

    return True


# Luvun haku
@app.route("/alkuluku/<int:luku>")
def alkuluku(luku):

    tulos = {
        "Number": luku,
        "isPrime": onko_alkuluku(luku)
    }

    return jsonify(tulos)


# Palvelin
if __name__ == "__main__":
    app.run(port=3000)
