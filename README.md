# Chatbot IA avec Rasa 🤖

**TP : Introduction à l'IA générative** **Réalisé par : Mohemd-Touzani**

---

## 📝 Description
Chatbot intelligent développé avec le framework Rasa, capable de :
* **Saluer** l'utilisateur.
* **Recommander** des restaurants de manière dynamique.
* **Répondre** aux demandes d'aide.

## 🛠 Technologies utilisées
* **Python** : 3.9
* **Rasa** : 3.6.21
* **Rasa SDK** : 3.6.2

---

## 📂 Structure du projet
L'organisation des fichiers suit l'architecture standard de Rasa :

```text
mon_chatbot_rasa/
├── data/
│   ├── nlu.yml        → Intentions de l'utilisateur (intents)
│   ├── stories.yml    → Scénarios et parcours de conversation
│   └── rules.yml      → Règles de dialogue fixes
├── actions/
│   └── actions.py     → Logique métier et actions personnalisées (Python)
├── domain.yml         → Réponses, slots et déclarations globales
├── config.yml         → Configuration du pipeline NLP et des politiques
└── endpoints.yml      → Connexion au serveur d'actions

🚀 Lancer le projet
Pour faire fonctionner le chatbot, vous devez utiliser deux terminaux séparés :

Étape 1 : Entraîner le modèle
Si vous venez de modifier les fichiers de données, lancez d'abord :

Bash
rasa train

Étape 2 : Démarrer les services
Terminal 1 — Serveur d'actions
Ce serveur gère les actions personnalisées définies dans actions.py.

Bash
rasa run actions

Terminal 2 — Chatbot
Pour interagir directement avec le chatbot dans votre console.

Bash
rasa shell


Projet réalisé dans le cadre du cursus de cybersécurité .



