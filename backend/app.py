from flask import Flask, request, jsonify
import pytesseract
from PIL import Image
import re
import speech_recognition as sr
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ---------- OCR & ENTITY EXTRACTION ----------
def extract_entities(text):
    data = {}

    name = re.search(r"Name[:\s]+([A-Za-z ]+)", text)
    dob = re.search(r"(\d{2}/\d{2}/\d{4})", text)
    aadhaar = re.search(r"\b\d{4}\s\d{4}\s\d{4}\b", text)
    pan = re.search(r"\b[A-Z]{5}[0-9]{4}[A-Z]\b", text)

    data["name"] = name.group(1) if name else ""
    data["dob"] = dob.group(1) if dob else ""
    data["aadhaar"] = aadhaar.group() if aadhaar else ""
    data["pan"] = pan.group() if pan else ""

    return data

# ---------- DOCUMENT UPLOAD ----------
@app.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    text = pytesseract.image_to_string(Image.open(path))
    extracted = extract_entities(text)

    return jsonify(extracted)

# ---------- VOICE INPUT ----------
@app.route("/voice", methods=["GET"])
def voice_input():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        audio = recognizer.listen(source)
        text = recognizer.recognize_google(audio, language="en-IN")

    return jsonify({"voice_text": text})

if __name__ == "__main__":
    app.run(debug=True)
