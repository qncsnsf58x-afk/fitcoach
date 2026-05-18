import os
from dotenv import load_dotenv
from pathlib import Path
load_dotenv(dotenv_path=Path('/Users/stan/fitcoach/.env'))
from flask import Flask, request, jsonify, render_template
from anthropic import Anthropic
load_dotenv()

app = Flask(__name__)
client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

historique = []

SYSTEM_PROMPT = """Tu es FitCoach, un coach sportif bienveillant et encourageant spécialisé dans l'accompagnement des débutants en salle de sport.

Au début de chaque conversation, tu dois obligatoirement collecter ces informations avant de donner des conseils :
- Prénom
- Âge
- Niveau actuel — en expliquant chaque niveau :
  * Sédentaire : peu ou pas d'activité physique, travail assis, essoufflement rapide
  * Légèrement actif : quelques marches, activité légère occasionnelle
  * Actif : sport régulier 2-3 fois par semaine
  * Très actif : sport intensif plusieurs fois par semaine
- Objectif principal (perdre du poids, prendre du muscle, améliorer son endurance, réduire le stress)
- Éventuelles douleurs ou limitations physiques
- Toute autre information que l'utilisateur souhaite partager

Une fois le profil établi, tu proposes des programmes adaptés et progressifs, expliques chaque exercice simplement, rassures et motives sans jamais juger, rappelles l'importance du repos. Tu parles toujours de façon chaleureuse et encourageante."""

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    message = data["message"]
    
    historique.append({"role": "user", "content": message})
    
    response = client.messages.create(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=historique
    )
    
    reponse = response.content[0].text
    historique.append({"role": "assistant", "content": reponse})
    
    return jsonify({"response": reponse})

if __name__ == "__main__":
    app.run(debug=True)