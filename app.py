from flask import Flask, render_template, request
import os
from color_detection import detect_skin_tone
from recommendation import recommend_outfit

app = Flask(__name__)
UPLOAD_FOLDER = r"static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        file = request.files["image"]
        occasion = request.form["occasion"]

        path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(path)

        tone = detect_skin_tone(path)
        rec = recommend_outfit(tone, occasion)

        result = {
            "tone" : tone,
            "styles" : rec["styles"],
            "colors" : rec["colors"],
            "image" : path
        }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)

