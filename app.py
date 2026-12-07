import os
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
from werkzeug.utils import secure_filename
from config import Config
from database import db, Vehicle, Detection, Violation
from detection.pipeline import process_image, process_video

app = Flask(__name__)
app.config.from_object(Config)
Path(app.config["UPLOAD_FOLDER"]).mkdir(parents=True, exist_ok=True)
Path(app.config["RESULT_FOLDER"]).mkdir(parents=True, exist_ok=True)
Path(app.config["SQLALCHEMY_DATABASE_URI"].replace("sqlite:///", "")).parent.mkdir(parents=True, exist_ok=True)
db.init_app(app)

with app.app_context():
    db.create_all()

ALLOWED = {"png", "jpg", "jpeg", "mp4", "avi", "mov", "mkv"}

def allowed_file(name):
    return "." in name and name.rsplit(".", 1)[1].lower() in ALLOWED

@app.route("/")
def index():
    return redirect(url_for("dashboard"))

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html",
        vehicle_count=Vehicle.query.count(),
        detection_count=Detection.query.count(),
        violation_count=Violation.query.count(),
        recent=Detection.query.order_by(Detection.created_at.desc()).limit(8).all())

@app.route("/detect", methods=["GET", "POST"])
def detect():
    result = None
    if request.method == "POST":
        file = request.files.get("media")
        if not file or not file.filename:
            flash("Choose an image or video first.", "warning")
            return redirect(url_for("detect"))
        if not allowed_file(file.filename):
            flash("Supported formats: JPG, JPEG, PNG, MP4, AVI, MOV, MKV.", "danger")
            return redirect(url_for("detect"))
        name = secure_filename(file.filename)
        saved = os.path.join(app.config["UPLOAD_FOLDER"], name)
        file.save(saved)
        ext = Path(name).suffix.lower()
        try:
            if ext in {".jpg", ".jpeg", ".png"}:
                result = process_image(saved, app.config["RESULT_FOLDER"])
            else:
                result = process_video(saved, app.config["RESULT_FOLDER"])
            for item in result.get("plates", []):
                plate_text = item.get("text", "").strip()
                vehicle = None
                if plate_text and plate_text != "UNREADABLE":
                    vehicle = Vehicle.query.filter_by(registration_number=plate_text).first()
                    if vehicle is None:
                        vehicle = Vehicle(registration_number=plate_text)
                        db.session.add(vehicle)
                row = Detection(
                    source_name=name,
                    plate_text=plate_text or "UNREADABLE",
                    result_path=result.get("result_file", ""),
                    confidence=float(item.get("confidence", 0))
                )
                db.session.add(row)
            db.session.commit()
        except Exception as exc:
            db.session.rollback()
            flash(f"Processing failed: {exc}", "danger")
    return render_template("detect.html", result=result)

@app.route("/vehicles")
def vehicles():
    return render_template("vehicles.html", vehicles=Vehicle.query.order_by(Vehicle.created_at.desc()).all())

@app.route("/violations")
def violations():
    return render_template("violations.html", violations=Violation.query.order_by(Violation.created_at.desc()).all())

@app.route("/reports")
def reports():
    return render_template("reports.html",
        total=Violation.query.count(),
        rows=Violation.query.order_by(Violation.created_at.desc()).all())

@app.route("/results/<path:filename>")
def results(filename):
    return send_from_directory(app.config["RESULT_FOLDER"], filename)

if __name__ == "__main__":
    app.run(debug=True)
