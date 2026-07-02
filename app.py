from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    image = request.files["image"]

    image.save(os.path.join(app.config["UPLOAD_FOLDER"], image.filename))

    caption = "A beautiful image."

    return render_template("index.html", caption=caption)

app.run(debug=True)