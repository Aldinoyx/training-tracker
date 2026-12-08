import os
from contextlib import closing

from flask import Flask, abort, redirect, render_template, request, url_for
from waitress import serve

from database import execute, get_db_connection

app = Flask(__name__)
TRENINGSTYPER = {"Fotball", "Kampsport", "Styrketrening", "Loping"}


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        trening = request.form.get("trening")
        minutter = request.form.get("minutter", type=int)
        if trening not in TRENINGSTYPER or minutter is None or not 1 <= minutter <= 2_147_483_647:
            abort(400, "Velg en treningstype og skriv inn et gyldig antall minutter.")

        with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
            execute(cursor, "INSERT INTO treningslogg (trening, minutter) VALUES (?, ?)",
                    (trening, minutter))
            conn.commit()
        return redirect(url_for("home"))

    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        execute(cursor, "SELECT id, trening, minutter FROM treningslogg ORDER BY id")
        treninger = cursor.fetchall()

    totalt = sum(trening[2] for trening in treninger)
    return render_template("index.html", treninger=treninger, totalt=totalt)


@app.post("/delete/<int:id>")
def slett(id):
    with closing(get_db_connection()) as conn, closing(conn.cursor()) as cursor:
        execute(cursor, "DELETE FROM treningslogg WHERE id = ?", (id,))
        conn.commit()
    return redirect(url_for("home"))


if __name__ == "__main__":
    serve(
        app,
        host=os.environ.get("TRACKER_HOST", "127.0.0.1"),
        port=int(os.environ.get("TRACKER_PORT", "5001")),
    )
