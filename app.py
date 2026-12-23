from flask import Flask, render_template, request
import os
from model import detector

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    file = request.files["image"]

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    result = detector.predict(filepath)

    return render_template(
        "index.html",
        image=filepath,
        label=result["label"],
        confidence=result["confidence"]
    )


if __name__ == "__main__":
    app.run(debug=True)
