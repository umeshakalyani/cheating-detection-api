from flask import Flask, request, jsonify
import os
from model.detector import detect_cheating

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    return "Cheating Detection API is Running"

@app.route('/detect', methods=['POST'])
def detect():
    if 'image' not in request.files:
        return jsonify({"error": "No image uploaded"}), 400

    file = request.files['image']
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    result = detect_cheating(filepath)

    return jsonify({
        "filename": file.filename,
        "cheating_detected": result
    })

if __name__ == '__main__':
    app.run(debug=True)