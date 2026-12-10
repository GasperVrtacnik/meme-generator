
from pathlib import Path
from uuid import uuid4
import os

from flask import Flask, render_template, request, url_for
from PIL import Image, ImageDraw, ImageFont, ImageOps, UnidentifiedImageError


app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024

MAPA_SLIK = Path(__file__).parent / "static" / "generated"
MAPA_SLIK.mkdir(parents=True, exist_ok=True)

PISAVA = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def dodaj_napis(slika, besedilo, zgoraj=True):
    """Na zgornji ali spodnji del slike doda napis."""

    besedilo = besedilo.strip().upper()[:80]

    if not besedilo:
        return

    risanje = ImageDraw.Draw(slika)
    velikost = max(16, slika.width // 12)

    while velikost > 12:
        pisava = ImageFont.truetype(PISAVA, velikost)
        okvir = risanje.textbbox((0, 0), besedilo, font=pisava)

        if okvir[2] - okvir[0] <= slika.width - 20:
            break

        velikost -= 2

    y = 15 if zgoraj else slika.height - 15
    sidro = "mt" if zgoraj else "mb"

    risanje.text(
        (slika.width // 2, y),
        besedilo,
        font=pisava,
        fill="white",
        stroke_width=3,
        stroke_fill="black",
        anchor=sidro
    )


@app.route("/", methods=["GET", "POST"])
def index():
    """Prikaze obrazec in obdela nalozeno sliko."""

    rezultat = None
    napaka = None

    if request.method == "POST":
        datoteka = request.files.get("image")
        zgornji = request.form.get("top_text", "")
        spodnji = request.form.get("bottom_text", "")

        if not datoteka or not datoteka.filename:
            napaka = "Najprej izberi sliko."
        else:
            try:
                with Image.open(datoteka.stream) as slika:
                    slika = ImageOps.exif_transpose(slika)
                    slika.thumbnail((1200, 1200))
                    slika = slika.convert("RGB")

                    dodaj_napis(slika, zgornji, True)
                    dodaj_napis(slika, spodnji, False)

                    ime = f"{uuid4().hex}.jpg"
                    slika.save(MAPA_SLIK / ime, "JPEG")

                    rezultat = url_for(
                        "static",
                        filename=f"generated/{ime}"
                    )

            except (UnidentifiedImageError, OSError, ValueError):
                napaka = "Izbrana datoteka ni veljavna slika."

    return render_template(
        "index.html",
        rezultat=rezultat,
        napaka=napaka
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
