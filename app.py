from flask import Flask, render_template, request, jsonify
from engine.draft_engine import generate_draft

app = Flask(
    __name__,
    template_folder="templates_web",
    static_folder="static"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate-draft", methods=["POST"])
def generate():
    data = request.json
    draft = generate_draft(data)
    return jsonify({"draft": draft})


if __name__ == "__main__":
    app.run(debug=True)

