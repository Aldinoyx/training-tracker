from flask import Flask, render_template, request, redirect
from database import get_db_connection

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    conn = get_db_connection()
    cursor = conn.cursor()

    typer = ["Fotball", "Kampsport", "Styrketrening", "Loping"]

    if request.method == "POST":
        trening = request.form["trening"]
        minutter = int(request.form["minutter"])

        if trening in typer and minutter > 0:
            cursor.execute("INSERT INTO treningslogg (trening, minutter) VALUES ('" + trening + "', " + str(minutter) + ")")
            conn.commit()

        conn.close()
        return redirect("/")

    cursor.execute("SELECT * FROM treningslogg")
    treninger = cursor.fetchall()

    totalt = 0

    for trening in treninger:
        totalt = totalt + trening[2]

    conn.close()

    return render_template("index.html", treninger=treninger, totalt=totalt)


@app.route("/delete/<int:id>", methods=["POST"])
def slett(id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM treningslogg WHERE id = " + str(id))

    conn.commit()
    conn.close()

    return redirect("/")


app.run(host="0.0.0.0", port=5000)