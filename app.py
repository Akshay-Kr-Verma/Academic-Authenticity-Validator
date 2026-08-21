import os
import uuid

from flask import Flask, render_template, request, redirect, url_for

from analyzer.document_analyzer import analyze_document
from analyzer.image_analyzer import analyze_image
from analyzer.metadata_analyzer import analyze_metadata
from analyzer.scoring_engine import calculate_score


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


ALLOWED_EXTENSIONS = {
    "pdf",
    "png",
    "jpg",
    "jpeg"
}


def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


@app.route("/")
def index():

    return render_template("index.html")


@app.route("/verify", methods=["POST"])
def verify():

    if "document" not in request.files:

        return redirect(url_for("index"))

    file = request.files["document"]

    if file.filename == "":
        return redirect(url_for("index"))

    if not allowed_file(file.filename):

        return "Unsupported file type", 400

    extension = file.filename.rsplit(".", 1)[1].lower()

    unique_name = str(uuid.uuid4()) + "." + extension

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        unique_name
    )

    file.save(filepath)

    # -------------------------
    # ANALYSIS
    # -------------------------

    document_result = analyze_document(filepath)

    image_result = analyze_image(filepath)

    metadata_result = analyze_metadata(filepath)

    final_result = calculate_score(
        document_result,
        image_result,
        metadata_result
    )

    return render_template(
        "result.html",
        filename=file.filename,
        document=document_result,
        image=image_result,
        metadata=metadata_result,
        result=final_result
    )


if __name__ == "__main__":

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )