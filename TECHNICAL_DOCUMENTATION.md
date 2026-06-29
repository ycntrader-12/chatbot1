# Documentation technique - Bank Chatbot Mini Project

## 1. Vue d'ensemble

Ce projet implémente un chatbot bancaire simple basé sur un architecture de type superviseur d'agents avec LangGraph et Groq.

Le système reçoit une question du client, la route vers un agent spécialisé puis génère une réponse cohérente.

### Fonctionnement principal

1. L'utilisateur saisit une demande.
2. Le superviseur analyse la requête.
3. L'agent approprié est sélectionné :
   - Crédit
   - Support technique
   - Documents
4. La réponse est renvoyée au client.

---

## 2. Architecture technique

### Composants

- Python 3.11+
- LangGraph pour la construction du graphe d'agents
- LangChain / LangChain Groq pour l'appel au modèle
- Groq API comme moteur de génération

### Flux de traitement

```text
Client -> Superviseur -> Agent spécialisé -> Réponse
```

### Rôle des agents

- Crédit : prêts, taux, remboursement, capacité d'emprunt
- Support technique : application, site web, carte bloquée, connexion
- Documents : relevés, attestations, RIB, duplicatas

---

## 3. Structure du projet

```text
bank_chatbot_mini_project/
├── bank_chatbot.py        # Logique principale du chatbot
├── Dockerfile             # Configuration Docker
├── requirements.txt       # Dépendances Python
├── README.md              # Présentation rapide du projet
├── RUNBOOK.md             # Procédure opérationnelle
└── TECHNICAL_DOCUMENTATION.md  # Documentation technique
```

### Fichiers principaux

- bank_chatbot.py : contient la configuration du modèle, les prompts, les nœuds d'agents et la logique de routage.
- Dockerfile : permet d'exécuter l'application dans un conteneur.
- requirements.txt : liste des bibliothèques Python nécessaires.

---

## 4. Prérequis

Avant de démarrer, assurez-vous d'avoir :

- Python 3.11 ou supérieur
- pip installé
- Docker (optionnel, pour l'exécution conteneurisée)
- Un accès à l'API Groq

---

## 5. Installation locale

### 5.1 Cloner le projet

```bash
git clone <url-du-repo>
cd bank_chatbot_mini_project
```

### 5.2 Créer un environnement virtuel

Sous Windows :

```bash
python -m venv .venv
.venv\Scripts\activate
```

Sous Linux/macOS :

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 5.3 Installer les dépendances

```bash
pip install -r requirements.txt
```

### 5.4 Lancer l'application

```bash
python bank_chatbot.py
```

Le programme démarre ensuite en mode interaction et attend les messages du client.

---

## 6. Configuration

### 6.1 Variable API Groq

Le projet utilise actuellement une clé API Groq intégrée dans le code.

Pour une version plus propre et plus sécurisée, il est recommandé de passer cette valeur via une variable d'environnement :

```bash
set GROQ_API_KEY=your_key_here
```

Puis dans le code, utiliser :

```python
import os
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
```

### 6.2 Choix du modèle

Le modèle utilisé est défini dans le fichier bank_chatbot.py par la variable MODEL_NAME.

Exemple :

```python
MODEL_NAME = "llama-3.1-8b-instant"
```

---

## 7. Procédure GitHub

### 7.1 Initialiser le dépôt

```bash
git init
git add .
git commit -m "Initial commit"
```

### 7.2 Créer un dépôt sur GitHub

1. Se connecter à GitHub.
2. Cliquer sur New repository.
3. Donner un nom au projet.
4. Choisir Public ou Private.
5. Créer le dépôt.

### 7.3 Ajouter l'origine distante

```bash
git remote add origin https://github.com/<username>/<repository>.git
git branch -M main
git push -u origin main
```

### 7.4 Travailler sur une branche

Créer une branche de travail avant chaque évolution :

```bash
git checkout -b feature/nom-de-la-fonctionnalite
```

### 7.5 Enregistrer et publier les modifications

```bash
git add .
git commit -m "Ajout de la fonctionnalité"
git push origin feature/nom-de-la-fonctionnalite
```

### 7.6 Ouvrir une Pull Request

1. Aller sur GitHub.
2. Ouvrir la page du dépôt.
3. Cliquer sur Compare & pull request.
4. Vérifier les modifications.
5. Valider la PR.

### Bonnes pratiques GitHub

- Utiliser des branches explicites.
- Faire des commits clairs et réguliers.
- Ajouter une description précise dans les PR.
- Ne jamais pousser de secrets ou de clés API en clair.

---

## 8. Étapes Docker

### 8.1 Construire l'image

```bash
docker build -t bank-chatbot:latest .
```

### 8.2 Lancer le conteneur en mode interactif

```bash
docker run -it --rm bank-chatbot:latest
```

### 8.3 Lancer le conteneur en arrière-plan

```bash
docker run -d --name bank-chatbot bank-chatbot:latest
```

### 8.4 Voir les logs

```bash
docker logs bank-chatbot
```

### 8.5 Arrêter le conteneur

```bash
docker stop bank-chatbot
```

### 8.6 Supprimer le conteneur et l'image

```bash
docker rm bank-chatbot
docker rmi bank-chatbot:latest
```

---

## 9. Dépannage courant

### Problème : erreur liée à l'API Groq

- Vérifier la clé API.
- Vérifier la connectivité réseau.
- Contrôler les quotas d'utilisation Groq.

### Problème : dépendances Python non trouvées

```bash
pip install -r requirements.txt
```

### Problème : échec du build Docker

- Vérifier que Docker Desktop est lancé.
- Vérifier la syntaxe du Dockerfile.
- Vérifier que les fichiers sont bien copiés dans l'image.

---

## 10. Recommandations de sécurité

- Ne pas stocker les clés API directement dans le code en production.
- Préférer les variables d'environnement ou un coffre-fort de secrets.
- Éviter de publier des fichiers sensibles sur GitHub.

---

## 11. Résumé rapide

Pour utiliser ce projet :

```bash
pip install -r requirements.txt
python bank_chatbot.py
```

Pour l'utiliser avec Docker :

```bash
docker build -t bank-chatbot:latest .
docker run -it --rm bank-chatbot:latest
```
