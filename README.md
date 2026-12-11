# ELIZA — Coach Fitness & Nutrition 💪

> Projet réalisé à Epitech Nice, republié ici en une seule version, sans l'historique de travail.

![Aperçu](docs/apercu.webp)

Bot Discord intelligent propulsé par Ollama (Llama3) qui offre des conseils personnalisés en fitness et nutrition.

## Prérequis

- **Python 3.11+**
- **Ollama** installé et fonctionnel ([ollama.com](https://ollama.com))
- Un **bot Discord** créé sur le [portail développeurs Discord](https://discord.com/developers/applications)

## Installation

```bash
# 1. Cloner le projet
git clone <repo-url>
cd ELIZA

# 2. Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Configurer les variables d'environnement
cp .env.example .env
# Éditer .env et ajouter ton DISCORD_TOKEN

# 5. Télécharger le modèle Ollama
ollama pull llama3

# 6. Lancer Ollama (dans un terminal séparé)
ollama serve

# 7. Lancer le bot
python run.py
```

## Configuration du bot Discord

1. Aller sur https://discord.com/developers/applications
2. Créer une nouvelle application
3. Aller dans **Bot** → copier le token → le mettre dans `.env`
4. Activer **Message Content Intent** dans les paramètres du bot
5. Aller dans **OAuth2** → URL Generator :
   - Scopes : `bot`, `applications.commands`
   - Permissions : `Send Messages`, `Read Message History`, `Embed Links`
6. Utiliser l'URL générée pour inviter le bot sur ton serveur

## Commandes

| Commande | Description |
|----------|-------------|
| `/start` | Message de bienvenue |
| `/help` | Affiche l'aide |
| `/reset` | Efface l'historique de conversation |
| `/imc <poids> <taille>` | Calcule l'IMC (kg, cm) |

## Conversation

- **En DM** : envoie directement un message au bot
- **En serveur** : mentionne le bot (`@ELIZA`) suivi de ta question

## Variables d'environnement

| Variable | Description | Défaut |
|----------|-------------|--------|
| `DISCORD_TOKEN` | Token du bot Discord | *requis* |
| `OLLAMA_HOST` | URL du serveur Ollama | `http://localhost:11434` |
| `OLLAMA_MODEL` | Modèle LLM à utiliser | `llama3` |
| `BOT_NAME` | Nom affiché du bot | `ELIZA` |
| `MAX_HISTORY` | Messages gardés en contexte | `20` |

## Structure du projet

```
ELIZA/
├── bot/
│   ├── __init__.py
│   ├── main.py          # Point d'entrée Discord
│   ├── config.py         # Configuration et system prompt
│   ├── llm.py            # Interface Ollama
│   ├── memory.py          # Mémoire conversationnelle SQLite
│   └── commands.py        # Commandes slash
├── landing/               # Landing page
├── docs/                  # Documentation
├── .env.example
├── requirements.txt
├── run.py
└── README.md
```

## Éthique

- Le bot se présente toujours comme une IA
- Aucun diagnostic médical — redirection vers un professionnel
- Conversations stockées en local uniquement (SQLite)
- Aucune donnée partagée avec des tiers

## Licence

Projet Epitech — usage éducatif.
