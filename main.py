from flask import Flask, render_template, request
import uuid
from werkzeug.utils import secure_filename
import os


ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app = Flask(__name__)

 
 
# --- make upload root absolute and guaranteed to exist ---
UPLOAD_ROOT = os.path.join(app.root_path, 'user_uploads')
os.makedirs(UPLOAD_ROOT, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_ROOT
# ---------------------------------------------------------

app.config['UPLOAD_FOLDER'] = UPLOAD_ROOT

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods=["GET", "POST"])
def create():
    myid = uuid.uuid4().hex  # string id

    if request.method == "POST":
        rec_id = request.form.get("myid") or uuid.uuid4().hex
        desc = request.form.get("text", "")

        record_dir = os.path.join(app.config['UPLOAD_FOLDER'], rec_id)
        os.makedirs(record_dir, exist_ok=True)  # <-- key change

        for key, file in request.files.items():
            if not file or not file.filename:
                continue
            filename = secure_filename(file.filename)
            file.save(os.path.join(record_dir, filename))

        with open(os.path.join(record_dir, "desc.txt"), "w", encoding="utf-8") as f:
            f.write(desc)

    return render_template("create.html", myid=myid)

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

app.run(debug=True)