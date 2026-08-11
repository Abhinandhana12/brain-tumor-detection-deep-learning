"""
Brain Tumor Detection - Flask Backend
------------------------------------------------
Serves the trained CNN (model/brain_tumor_model.h5) behind a simple
REST endpoint and renders the frontend page.

Run:
    python app.py
Then open http://127.0.0.1:5000 in your browser.
"""

import os
import io
import base64
import numpy as np
from flask import Flask, request, jsonify, render_template
from PIL import Image
import tensorflow as tf

APP_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(APP_DIR, "model", "brain_tumor_model.h5")
IMG_SIZE = 96
ALLOWED_EXT = {"png", "jpg", "jpeg", "bmp"}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB upload limit

print("Loading model...")
model = tf.keras.models.load_model(MODEL_PATH)
print("Model loaded.")


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXT


def preprocess(image_bytes):
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB").resize((IMG_SIZE, IMG_SIZE))
    arr = np.array(img, dtype=np.float32) / 255.0
    return arr, img


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    if "scan" not in request.files:
        return jsonify({"error": "No file uploaded. Field name must be 'scan'."}), 400

    file = request.files["scan"]
    if file.filename == "":
        return jsonify({"error": "No file selected."}), 400
    if not allowed_file(file.filename):
        return jsonify({"error": "Unsupported file type. Use JPG, JPEG, PNG, or BMP."}), 400

    try:
        image_bytes = file.read()
        arr, resized_img = preprocess(image_bytes)
    except Exception:
        return jsonify({"error": "Could not read this file as an image."}), 400

    batch = np.expand_dims(arr, axis=0)
    prob_tumor = float(model.predict(batch, verbose=0)[0][0])

    label = "tumor" if prob_tumor >= 0.5 else "no_tumor"
    confidence = prob_tumor if label == "tumor" else 1 - prob_tumor

    # Send back a preview thumbnail so the frontend can show exactly what was analyzed
    buf = io.BytesIO()
    resized_img.save(buf, format="PNG")
    preview_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

    return jsonify({
        "label": label,
        "confidence": round(confidence * 100, 2),
        "prob_tumor": round(prob_tumor * 100, 2),
        "prob_no_tumor": round((1 - prob_tumor) * 100, 2),
        "preview": f"data:image/png;base64,{preview_b64}",
    })


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)
