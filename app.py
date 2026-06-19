from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from generator import generate_dungeon

load_dotenv()

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    theme = data.get("theme", "").strip()
    system = data.get("system", "D&D 5e")
    difficulty = data.get("difficulty", "Médio")

    if not theme:
        return jsonify({"error": "Tema não informado"}), 400

    result = generate_dungeon(theme, system, difficulty)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
