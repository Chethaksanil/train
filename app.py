from flask import Flask, request, jsonify
import os
import time
from werkzeug.utils import secure_filename
from flask import Flask, request, jsonify, send_from_directory, render_template
app = Flask(__name__)

# Storage folder
UPLOAD_FOLDER = "dataset"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/upload", methods=["POST"])
def upload_image():
    label = request.form.get("label")   # original or fake
    img_type = request.form.get("type") # A or B
    file = request.files.get("image")

    if not file:
        return jsonify({"error": "No file received"}), 400

    # Create label folder
    label_folder = os.path.join(UPLOAD_FOLDER, label)
    os.makedirs(label_folder, exist_ok=True)

    # filename like: original_A_1713456800.jpg
    filename = f"{label}_{img_type}_{int(time.time())}.jpg"
    filename = secure_filename(filename)
    filepath = os.path.join(label_folder, filename)

    file.save(filepath)

    return jsonify({"status": "success", "path": filepath})

@app.route("/capture")
def capture_page():
    return render_template("index.html")
@app.route("/", methods=["GET"])

def home():
    return "Training App Backend Running 🚀"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
