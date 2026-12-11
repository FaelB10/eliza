# Documentation Technique — ELIZA Coach Fitness & Nutrition

## 1. Architecture générale

### Diagramme d'architecture (Mermaid)

```mermaid
graph TB
    subgraph Discord
        U[Utilisateur Discord]
        DC[Discord API]
    end

    subgraph "Serveur ELIZA"
        BOT[Bot Discord<br>discord.py]
        CMD[Commandes Slash<br>/start /help /reset /imc]
        MEM[Mémoire<br>SQLite - aiosqlite]
        LLM_INT[Interface LLM<br>ollama-python]
    end

    subgraph "LLM Local"
        OLL[Ollama Server<br>localhost:11434]
        MOD[Llama3 / Mistral]
    end

    U -->|Message / Commande| DC
    DC -->|Event| BOT
    BOT -->|Slash commands| CMD
    BOT -->|Message texte| LLM_INT
    BOT <-->|Lecture / Écriture| MEM
    LLM_INT -->|Prompt + historique| OLL
    OLL -->|Réponse| LLM_INT
    OLL --- MOD
    LLM_INT -->|Réponse formatée| BOT
    BOT -->|Reply| DC
    DC -->|Message| U

    style U fill:#5865F2,stroke:#fff,color:#fff
    style BOT fill:#00D166,stroke:#fff,color:#fff
    style OLL fill:#FF6B35,stroke:#fff,color:#fff
    style MEM fill:#FFA500,stroke:#fff,color:#fff
```

### Flux de traitement d'un message

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant D as Discord
    participant B as Bot ELIZA
    participant M as SQLite (Mémoire)
    participant L as Ollama (LLM)

    U->>D: Envoie un message (@ELIZA ou DM)
    D->>B: Event on_message
    B->>B: Vérifie si le message est destiné au bot
    B->>B: Nettoie le message (retire la mention)
    B->>D: Déclenche typing indicator
    B->>M: get_history(user_id)
    M-->>B: Historique des messages (max 20)
    B->>L: chat(system_prompt + historique + message)
    L-->>B: Réponse générée
    B->>M: save_message(user_id, "user", message)
    B->>M: save_message(user_id, "assistant", réponse)
    B->>D: reply(réponse)
    D->>U: Affiche la réponse
```

---

## 2. Structure du projet

```
ELIZA/
├── bot/
│   ├── __init__.py          # Package Python
│   ├── main.py              # Point d'entrée — events Discord
│   ├── config.py            # Configuration — env vars + system prompt
│   ├── llm.py               # Interface Ollama — envoi/réception LLM
│   ├── memory.py            # Mémoire conversationnelle — SQLite async
│   └── commands.py          # Commandes slash — /start /help /reset /imc
├── landing/
│   ├── index.html           # Landing page
│   ├── style.css            # Styles CSS
│   └── assets/              # Images et ressources
├── docs/
│   ├── marketing_report.md  # Rapport marketing et éthique
│   ├── technical_doc.md     # Cette documentation
│   └── demo_script.md       # Script de démo keynote
├── .env.example             # Template des variables d'environnement
├── .gitignore               # Fichiers ignorés par Git
├── requirements.txt         # Dépendances Python
├── run.py                   # Lanceur du bot
└── README.md                # Guide d'installation rapide
```

---

## 3. Modules détaillés

### 3.1 `bot/config.py` — Configuration

**Rôle** : Centralise toute la configuration du bot.

| Variable | Source | Défaut | Description |
|----------|--------|--------|-------------|
| `DISCORD_TOKEN` | `.env` | — | Token d'authentification Discord |
| `OLLAMA_HOST` | `.env` | `http://localhost:11434` | URL du serveur Ollama |
| `OLLAMA_MODEL` | `.env` | `llama3` | Modèle LLM à utiliser |
| `BOT_NAME` | `.env` | `ELIZA` | Nom affiché du bot |
| `MAX_HISTORY` | `.env` | `20` | Nombre max de messages en contexte |
| `SYSTEM_PROMPT` | Code | — | Personnalité et règles du bot |

**System prompt** : Définit ELIZA comme coach fitness/nutrition avec :
- Ton motivant et bienveillant (tutoiement)
- Domaine d'expertise strict (fitness, nutrition, bien-être)
- Refus de diagnostic médical
- Transparence sur son statut d'IA
- Format de réponse structuré

### 3.2 `bot/main.py` — Point d'entrée Discord

**Rôle** : Gère la connexion Discord et le routage des messages.

**Events** :
- `on_ready()` : Initialise la DB, synchronise les commandes slash, définit le statut
- `on_message()` : Traite les messages texte destinés au bot

**Logique de routage** :
1. Ignore les messages du bot lui-même
2. Accepte les DM et les messages avec mention `@ELIZA`
3. Nettoie la mention du message
4. Active le typing indicator
5. Récupère l'historique → envoie au LLM → sauvegarde → reply
6. Découpe les réponses > 2000 caractères (limite Discord)

### 3.3 `bot/llm.py` — Interface Ollama

**Rôle** : Communique avec le serveur Ollama de manière asynchrone.

**Fonction `ask_llm(history, user_message)`** :
- Construit le tableau de messages : system prompt + historique + nouveau message
- Appelle `client.chat()` en async
- Gestion d'erreurs à deux niveaux :
  - `ResponseError` : erreur du modèle (mauvais modèle, etc.)
  - `Exception` : serveur Ollama inaccessible

### 3.4 `bot/memory.py` — Mémoire conversationnelle

**Rôle** : Stockage persistant des conversations dans SQLite.

**Schéma de la table** :

| Colonne | Type | Description |
|---------|------|-------------|
| `id` | INTEGER (PK) | Auto-increment |
| `user_id` | TEXT | ID Discord de l'utilisateur |
| `role` | TEXT | "user" ou "assistant" |
| `content` | TEXT | Contenu du message |
| `timestamp` | DATETIME | Date/heure automatique |

**Fonctions** :
- `init_db()` : Crée la table si elle n'existe pas
- `save_message(user_id, role, content)` : Insère un message
- `get_history(user_id)` : Récupère les N derniers messages (chronologique)
- `clear_history(user_id)` : Efface l'historique (`/reset`)

### 3.5 `bot/commands.py` — Commandes slash

| Commande | Paramètres | Description |
|----------|-----------|-------------|
| `/start` | — | Embed de bienvenue avec présentation des fonctionnalités |
| `/help` | — | Aide complète avec exemples de questions |
| `/reset` | — | Efface l'historique (réponse éphémère) |
| `/imc` | `poids` (float), `taille` (float) | Calcul IMC avec classification OMS et conseil |

---

## 4. Dépendances

| Package | Version | Usage |
|---------|---------|-------|
| `discord.py` | 2.4.0 | Framework bot Discord |
| `ollama` | 0.4.7 | Client Python pour Ollama |
| `python-dotenv` | 1.1.0 | Chargement des variables `.env` |
| `aiosqlite` | 0.21.0 | SQLite asynchrone |

---

## 5. Guide d'installation et de test

### Prérequis
- Python 3.11 ou supérieur
- Ollama installé (https://ollama.com)
- Un bot Discord créé sur le portail développeurs

### Installation pas à pas

```bash
# Cloner le dépôt
git clone https://github.com/EpitechBachelorPromo2028/B-AIA-210-NCE-2-1-eliza-3.git
cd B-AIA-210-NCE-2-1-eliza-3

# Environnement virtuel
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# Dépendances
pip install -r requirements.txt

# Configuration
cp .env.example .env
# Éditer .env avec votre DISCORD_TOKEN

# Télécharger le modèle
ollama pull llama3

# Lancer Ollama (terminal séparé)
ollama serve

# Lancer le bot
python run.py
```

### Configuration Discord détaillée

1. **Créer l'application** : https://discord.com/developers/applications → New Application
2. **Créer le bot** : Onglet Bot → Add Bot → Copier le token
3. **Activer les intents** : Bot → Privileged Gateway Intents → Message Content Intent ✅
4. **Générer le lien d'invitation** :
   - OAuth2 → URL Generator
   - Scopes : `bot`, `applications.commands`
   - Permissions : `Send Messages`, `Read Message History`, `Embed Links`
5. **Inviter le bot** : Ouvrir l'URL générée dans un navigateur

### Tests manuels

| Test | Action | Résultat attendu |
|------|--------|-----------------|
| Connexion | Lancer `python run.py` | Message "✅ ELIZA connecté" dans le terminal |
| `/start` | Taper `/start` dans Discord | Embed de bienvenue avec fonctionnalités |
| `/help` | Taper `/help` | Embed d'aide avec commandes et exemples |
| `/imc 75 180` | Taper la commande | Embed avec IMC = 23.1, catégorie "Poids normal" |
| `/imc -5 180` | Valeur négative | Message d'erreur |
| `/reset` | Taper `/reset` | Message éphémère de confirmation |
| Mention bot | `@ELIZA donne-moi un programme musculation` | Réponse LLM avec programme structuré |
| DM | Envoyer un DM au bot | Réponse LLM en message privé |
| Mémoire | Poser une question de suivi | Réponse cohérente avec le contexte |
| Ollama KO | Arrêter Ollama, envoyer un message | Message d'erreur gracieux |
| Hors périmètre | `@ELIZA quelle est la capitale de la France ?` | Redirection vers le fitness |
| Question médicale | `@ELIZA j'ai une douleur au genou` | Redirection vers un professionnel de santé |

---

## 6. Exemples de conversations

### Exemple 1 — Programme d'entraînement

```
👤 Utilisateur : @ELIZA Je débute la musculation, tu peux me faire un programme 3 jours/semaine ?

💪 ELIZA : Super décision de te lancer ! Voici un programme full-body débutant sur 3 jours :

**Jour A — Haut du corps**
• Développé couché : 3×10
• Rowing haltères : 3×10
• Développé épaules : 3×10
• Curl biceps : 2×12
• Dips ou extensions triceps : 2×12

**Jour B — Bas du corps**
• Squats : 4×10
• Fentes marchées : 3×10/jambe
• Leg curl machine : 3×12
• Mollets debout : 3×15
• Gainage : 3×30s

**Jour C — Full body léger**
• Pompes : 3×max
• Tractions assistées : 3×8
• Presse à cuisses : 3×12
• Planche : 3×30s
• Cardio léger : 15 min

Repose-toi au moins 1 jour entre chaque séance. Tu veux que j'adapte les charges ? 🏋️
```

### Exemple 2 — Conseil nutrition

```
👤 Utilisateur : Qu'est-ce que je devrais manger avant le sport ?

💪 ELIZA : Le repas pré-training est crucial pour ta performance ! Voici mes recommandations :

**2-3h avant** (repas complet) :
• Glucides complexes : riz, pâtes, patate douce
• Protéines maigres : poulet, poisson, oeufs
• Peu de graisses pour faciliter la digestion

**30-60 min avant** (collation légère) :
• Banane + beurre de cacahuète
• Yaourt grec + miel
• Barre de céréales

**À éviter** : repas trop gras ou trop fibreux juste avant l'effort.

**Hydratation** : 500ml d'eau dans les 2h précédant l'entraînement 💧

Tu veux un plan repas complet pour une journée d'entraînement ? 🥗
```

### Exemple 3 — Calcul IMC (commande slash)

```
👤 Utilisateur : /imc poids:82 taille:175

💪 ELIZA :
┌──────────────────────────┐
│ 📊 Résultat IMC          │
│                          │
│ Poids : 82 kg            │
│ Taille : 175 cm          │
│ IMC : 26.8               │
│ Catégorie : Surpoids     │
│                          │
│ 💡 Un rééquilibrage      │
│ alimentaire et une       │
│ activité régulière       │
│ peuvent t'aider.         │
│                          │
│ ⚠️ L'IMC ne prend pas en │
│ compte la masse          │
│ musculaire.              │
└──────────────────────────┘
```

### Exemple 4 — Gestion d'erreur (question médicale)

```
👤 Utilisateur : @ELIZA j'ai une douleur intense au genou gauche depuis 3 jours

💪 ELIZA : Je comprends que ça doit être inquiétant. Cependant, **je suis une IA et je ne suis pas qualifiée pour poser un diagnostic médical**.

Une douleur persistante au genou peut avoir de nombreuses causes et nécessite un examen professionnel.

**Je te recommande** :
• De consulter un **médecin ou kinésithérapeute** rapidement
• D'éviter les exercices qui sollicitent le genou en attendant
• D'appliquer de la glace si c'est une douleur récente

Ta santé passe avant tout — un professionnel pourra te donner un diagnostic fiable et un traitement adapté. 🏥
```

### Exemple 5 — Question hors périmètre

```
👤 Utilisateur : @ELIZA c'est quoi le meilleur investissement en bourse ?

💪 ELIZA : Bonne question, mais ce n'est pas mon domaine d'expertise ! Je suis spécialisée en **fitness et nutrition** uniquement.

Par contre, je peux t'aider avec :
• Un programme d'entraînement adapté à tes objectifs
• Des conseils nutrition pour optimiser ta santé
• Le calcul de ton IMC avec `/imc`

Qu'est-ce qui t'intéresse côté fitness ? 💪
```
