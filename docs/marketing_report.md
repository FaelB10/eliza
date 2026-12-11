# Rapport Marketing — ELIZA Coach Fitness & Nutrition

## 1. Cible identifiée

### Marché cible
Le marché du fitness et du bien-être numérique, en pleine croissance (+15% par an en Europe).
ELIZA cible spécifiquement les utilisateurs de Discord dans la tranche 18-35 ans, actifs en salle de sport ou en home training, cherchant des conseils accessibles et gratuits.

### Personas utilisateurs

#### Persona 1 — Lucas, 22 ans, étudiant sportif
- **Profil** : Étudiant en informatique, pratique la musculation 4x/semaine
- **Besoins** : Optimiser sa nutrition avec un budget serré, varier ses programmes
- **Frustrations** : Les coachs en ligne sont trop chers (50-100€/mois), les apps sont génériques
- **Usage Discord** : Quotidien, membre de serveurs gaming et fitness
- **Objectif avec ELIZA** : Obtenir des plans repas adaptés et des conseils de progression gratuits

#### Persona 2 — Sarah, 28 ans, active en reconversion fitness
- **Profil** : Employée de bureau, débute la musculation depuis 3 mois
- **Besoins** : Comprendre les bases nutrition, avoir un programme débutant structuré
- **Frustrations** : Information contradictoire sur internet, peur de mal faire
- **Usage Discord** : Régulier, membre de communautés bien-être
- **Objectif avec ELIZA** : Un guide fiable et patient qui répond à ses questions basiques sans jugement

#### Persona 3 — Karim, 31 ans, coach indépendant
- **Profil** : Coach sportif indépendant avec une communauté Discord de 200 membres
- **Besoins** : Automatiser les réponses aux questions récurrentes de ses clients
- **Frustrations** : Passe trop de temps à répondre aux mêmes questions (macros, exercices de substitution)
- **Usage Discord** : Quotidien, gère son propre serveur
- **Objectif avec ELIZA** : Déléguer le support de niveau 1 au bot pour se concentrer sur le coaching personnalisé

---

## 2. Objectifs du chatbot

| Objectif | Description | Priorité |
|----------|-------------|----------|
| **Acquisition** | Attirer de nouveaux membres sur les serveurs fitness Discord | Haute |
| **Rétention** | Fidéliser les utilisateurs grâce à des conseils personnalisés et contextuels | Haute |
| **Automation** | Automatiser les réponses FAQ fitness/nutrition (80% des questions récurrentes) | Haute |
| **Communication** | Fournir un point de contact 24/7 pour la communauté | Moyenne |

### Besoins identifiés → Fonctionnalités

| Besoin utilisateur | Fonctionnalité ELIZA |
|--------------------|---------------------|
| Avoir un programme adapté | Génération de programmes via LLM |
| Comprendre la nutrition | Conseils nutritionnels personnalisés |
| Suivre ses métriques | Commande `/imc` avec classification OMS |
| Poser des questions à toute heure | Bot disponible 24/7 |
| Avoir un suivi cohérent | Mémoire conversationnelle par utilisateur |
| Ne pas recevoir de mauvais conseils médicaux | Garde-fous éthiques dans le system prompt |

---

## 3. Value Chain — Impact métier

```
┌─────────────┐    ┌──────────────┐    ┌───────────────┐    ┌──────────────┐
│ ACQUISITION │───>│  ENGAGEMENT  │───>│   RÉTENTION   │───>│  MONÉTISATION │
│             │    │              │    │               │    │   (optionnel) │
│ Landing page│    │ Conversation │    │ Mémoire       │    │ Plans premium │
│ Discord     │    │ Commandes    │    │ contextuelle  │    │ Coaching      │
│ invite link │    │ /start /help │    │ Personnalité  │    │ sponsorisé    │
│             │    │ IMC          │    │ attachante    │    │               │
└─────────────┘    └──────────────┘    └───────────────┘    └──────────────┘
      │                   │                    │                    │
   Impact:             Impact:              Impact:             Impact:
   +200 users/mois    +3 interactions/     Taux de rétention   Revenu potentiel
   (projection)       user/semaine         >60% à 30 jours    ~500€/mois
```

### Détail de la value chain

1. **Acquisition** — La landing page et le lien d'invitation Discord sont les points d'entrée. La proposition de valeur est claire : coaching fitness IA gratuit.

2. **Engagement** — Les commandes slash (`/start`, `/help`, `/imc`) créent une première interaction positive. La qualité des réponses LLM encourage l'utilisateur à poser d'autres questions.

3. **Rétention** — La mémoire conversationnelle crée de la continuité. L'utilisateur revient car ELIZA "se souvient" de ses objectifs et adapte ses réponses.

4. **Monétisation (optionnelle)** — Possibilité de plans premium (programmes détaillés, suivi hebdomadaire) ou partenariats avec des marques de nutrition sportive.

---

## 4. KPIs mesurables

### KPIs primaires

| KPI | Cible M1 | Cible M3 | Cible M6 | Méthode de mesure |
|-----|----------|----------|----------|-------------------|
| Utilisateurs actifs mensuels | 50 | 200 | 500 | Comptage utilisateurs uniques en DB |
| Messages traités/jour | 100 | 500 | 1500 | Comptage entrées en base |
| Taux de rétention J30 | 40% | 55% | 65% | Users actifs à J+30 / nouveaux users |
| Temps de réponse moyen | <5s | <3s | <3s | Timestamps en logs |
| Taux de satisfaction | 70% | 80% | 85% | Réaction emoji ou commande feedback |

### KPIs secondaires

| KPI | Cible | Méthode |
|-----|-------|---------|
| Commandes `/imc` utilisées/semaine | 50+ | Comptage logs |
| Taux de fallback (erreur LLM) | <5% | Ratio erreurs/total |
| Nombre de `/reset` (abandon conversation) | <15% | Comptage logs |
| Durée moyenne de session | >5 messages | Analyse base |

---

## 5. Projection ROI chiffrée

### Coûts

| Poste | Coût initial | Coût mensuel |
|-------|-------------|-------------|
| Développement (200h × 0€ interne) | 0€ | — |
| Serveur (VPS pour Ollama) | — | 15€ |
| Nom de domaine | 12€/an | 1€ |
| Discord Bot Hosting | 0€ (self-hosted) | 0€ |
| **Total** | **12€** | **16€/mois** |

### Valeur générée (comparaison avec alternatives)

| Élément | Coût alternatif humain | Coût avec ELIZA | Économie |
|---------|----------------------|-----------------|----------|
| Coach en ligne (réponses Q&A) | 2 400€/mois (1 coach mi-temps) | 16€/mois | 2 384€/mois |
| Support communauté | 800€/mois (modérateur) | 0€ | 800€/mois |
| Création de contenu (FAQ) | 400€/mois | 0€ | 400€/mois |
| **Total** | **3 600€/mois** | **16€/mois** | **3 584€/mois** |

### ROI à 6 mois
- **Investissement total** : 12€ + (16€ × 6) = **108€**
- **Économie totale** : 3 584€ × 6 = **21 504€**
- **ROI** : (21 504 - 108) / 108 = **19 811%**

> Note : Ce ROI est calculé sur la base d'un remplacement de services humains équivalents. En contexte éducatif/communautaire, la valeur réelle se mesure en engagement et satisfaction utilisateur.

---

## 6. Assessment éthique

### 6.1 Privacy (Vie privée)

| Risque | Niveau | Mitigation |
|--------|--------|------------|
| Stockage de données personnelles | Moyen | Données en SQLite local uniquement, pas de cloud |
| Profilage utilisateur | Faible | Mémoire limitée à 20 messages, pas de profilage long terme |
| Partage avec des tiers | Nul | Aucune API externe pour les données utilisateur |
| Données sensibles de santé | Moyen | Le bot refuse les questions médicales, pas de stockage de données de santé |

**Mesures implémentées** :
- Commande `/reset` pour que l'utilisateur puisse effacer son historique
- Stockage uniquement de l'ID Discord (pseudonymisé) et du contenu des messages
- Base de données locale, non accessible depuis l'extérieur
- Aucun log envoyé à des services tiers

### 6.2 Biais identifiés

| Biais | Description | Impact | Mitigation |
|-------|-------------|--------|------------|
| Biais de genre | Le modèle LLM peut avoir des préjugés sur les objectifs fitness selon le genre | Moyen | System prompt neutre, pas d'hypothèse sur le genre |
| Biais corporel | Risque de promouvoir des standards corporels irréalistes | Élevé | L'IMC est présenté comme indicateur limité, pas comme objectif absolu |
| Biais culturel | Conseils nutrition centrés sur l'alimentation occidentale | Moyen | Le prompt encourage la diversité alimentaire |
| Biais de performance | Valorisation excessive de la performance sportive | Faible | Le prompt met le bien-être avant la performance |
| Biais du modèle | Hallucinations potentielles du LLM (fausses informations) | Élevé | Disclaimer systématique, refus des diagnostics médicaux |

### 6.3 Dépendance

| Risque | Mitigation |
|--------|------------|
| Dépendance à l'IA pour des conseils de santé | Message explicite que l'IA ne remplace pas un professionnel |
| Remplacement de l'interaction humaine | Encouragement à consulter un coach certifié pour un suivi personnalisé |
| Sur-confiance dans les réponses du bot | Rappels réguliers des limites de l'IA |

### 6.4 Transparence

- Le bot se présente **toujours** comme une IA dès le message de bienvenue
- Les limites sont mentionnées dans le footer de chaque embed
- Le code source est ouvert (GitHub public)
- Le system prompt est documenté et auditable
- Les biais sont documentés dans ce rapport

### 6.5 Responsabilité

- **Responsable du bot** : L'équipe de développement Epitech
- **Pas de conseil médical** : Clause explicite dans le system prompt
- **Droit à l'oubli** : Commande `/reset` disponible pour tous les utilisateurs
- **Signalement** : Les utilisateurs peuvent signaler des réponses problématiques aux administrateurs du serveur

---

## 7. Analyse concurrentielle

| Solution | Prix | Personnalisation | Vie privée | Disponibilité |
|----------|------|-----------------|------------|---------------|
| Coach humain | 50-150€/mois | Très haute | Haute | Limitée |
| MyFitnessPal | 10€/mois | Moyenne | Faible (cloud) | 24/7 |
| ChatGPT (direct) | 20€/mois | Faible (généraliste) | Faible (OpenAI) | 24/7 |
| **ELIZA** | **Gratuit** | **Haute (system prompt dédié)** | **Très haute (local)** | **24/7** |

### Avantages compétitifs d'ELIZA
1. **Gratuit** — Aucun abonnement, LLM local
2. **Spécialisé** — System prompt dédié fitness/nutrition, pas un chatbot généraliste
3. **Respectueux de la vie privée** — Tout est en local, zéro data en cloud
4. **Intégré à Discord** — Là où la communauté fitness est déjà active
5. **Contextuel** — Mémoire conversationnelle pour des réponses personnalisées
