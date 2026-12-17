from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)


# Tietokanta
def yhdista_tietokantaan():
    return mysql.connector.connect(
        host="localhost",
        port=3306,
        database="flight_game",
        user="root",
        password="OMA_SALASANA"
    )


# Lentokenttä
@app.route("/kentta/<icao>")
@app.route("/kenttä/<icao>")
def hae_kentta(icao):

    yhteys = yhdista_tietokantaan()
    kursori = yhteys.cursor(dictionary=True)

    sql = """
        SELECT ident, name, municipality
        FROM airport
        WHERE ident = %s
    """

    kursori.execute(sql, (icao.upper(),))
    kentta = kursori.fetchone()

    kursori.close()
    yhteys.close()

    if kentta:
        tulos = {
            "ICAO": kentta["ident"],
            "Name": kentta["name"],
            "Municipality": kentta["municipality"]
        }

        return jsonify(tulos)

    else:
        return jsonify({"error": "Lentokenttaa ei loytynyt"}), 404


# Palvelin
if __name__ == "__main__":
    app.run(port=3000)