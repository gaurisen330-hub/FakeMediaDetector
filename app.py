from flask import Flask, render_template, request
import os
import joblib

app = Flask(__name__)

model = joblib.load("models/model.pkl")
vectorizer = joblib.load("models/vectorizer.pkl")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- TEXT ----------------
@app.route("/predict", methods=["POST"])
def predict():
    text = request.form["text"]

    vec = vectorizer.transform([text])
    result = model.predict(vec)[0]

    output = "REAL NEWS ✅" if result == 1 else "FAKE NEWS ❌"

    return render_template("index.html", prediction=output)


# ---------------- IMAGE ----------------
@app.route("/upload_image", methods=["POST"])
def upload_image():
    file = request.files["image"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    # AI placeholder (next step real model)
    prediction = "🖼 Image received → AI analysis: REAL (demo)"

    return render_template("index.html", prediction=prediction)


# ---------------- AUDIO ----------------
@app.route("/upload_audio", methods=["POST"])
def upload_audio():
    file = request.files["audio"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    prediction = "🎤 Audio received → AI analysis: FAKE (demo)"

    return render_template("index.html", prediction=prediction)


# ---------------- VIDEO ----------------
@app.route("/upload_video", methods=["POST"])
def upload_video():
    file = request.files["video"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    prediction = "🎥 Video received → Deepfake scan: PENDING (demo)"

    return render_template("index.html", prediction=prediction)


if __name__ == "__main__":
    app.run(debug=True)