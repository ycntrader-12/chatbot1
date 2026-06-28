# 📋 RUNBOOK - Chatbot Bancaire

## Informations du Service

| Élément | Valeur |
|---------|--------|
| Nom | Chatbot Service Client Bancaire |
| Langage | Python 3.11 |
| Framework | LangGraph (Agent Supervisor) |
| LLM | Groq API (Llama 3 8B) |

## Démarrage

### Environnement Local
```bash
# 1. Cloner / extraire le projet
cd bank_chatbot_project

# 2. Créer un environnement virtuel (recommandé)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou: venv\Scripts\activate  # Windows

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer
python bank_chatbot.py
```

### Docker
```bash
# Build
docker build -t bank-chatbot:latest .

# Run interactif
docker run -it --rm bank-chatbot:latest

# Run en arrière-plan
docker run -d --name bank-chatbot bank-chatbot:latest
```

## Dépannage

| Problème | Cause probable | Solution |
|----------|---------------|----------|
| Erreur API Groq | Clé invalide / quota | Vérifier la clé API dans le code |
| Module non trouvé | Dépendances manquantes | `pip install -r requirements.txt` |
| Parsing JSON failed | Réponse LLM non-JSON | Le superviseur bascule sur "support" par défaut |
| Connexion refusée | Proxy/Firewall | Vérifier la connectivité internet |

## Monitoring

- Les logs affichent le routing du superviseur : `[SUPERVISOR] Route vers: X`
- En cas d'erreur de parsing JSON, l'agent "support" est utilisé par défaut

## Mise à jour du modèle

Modifier la variable `MODEL_NAME` dans `bank_chatbot.py` :
```python
MODEL_NAME = "llama3-70b-8192"  # Pour un modèle plus puissant
```

## Sécurité

- La clé API est hardcodée dans le fichier Python (version minimisée)
- En production : utiliser des variables d'environnement ou un vault
