import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import openai

# ---------------------------------------------------
# Lade .env und initialisiere Flask
# ---------------------------------------------------
load_dotenv()
app = Flask(__name__)
CORS(app)  # Erlaubt Zugriff von externen HTML-Seiten

# OpenAI Key aus .env
openai.api_key = os.getenv("OPENAI_API_KEY")

# ---------------------------------------------------
# POST-Endpunkt für OpenAI-Anfragen
# ---------------------------------------------------
@app.route("/ask", methods=["POST"])
def ask_openai():
    try:
        data = request.json
        prompt = data.get("Wie wird das wetter heute?", "")

        # Anfrage an OpenAI
        response = openai.responses.create(
            model="gpt-4.1-mini",  # Du kannst hier ein beliebiges Modell wählen
            input=prompt
        )

        # Antwort 1:1 zurückgeben
        # Bei den neuen Clients steckt der Text hier:
        answer = response.output[0].content[0].text

        return jsonify({"response": answer})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------------------------------------------
# Optional: Healthcheck
# ---------------------------------------------------
@app.route("/", methods=["GET"])
def health():
    return "OpenAI Docker Backend läuft!", 200

# ---------------------------------------------------
# Starte Flask
# ---------------------------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("FLASK_RUN_PORT", 5000)))
