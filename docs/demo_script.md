# Script de Démo — Keynote ELIZA (3-5 minutes)

## Slide 1 — Introduction (30 secondes)

**Dire** :
> Bonjour à tous. Aujourd'hui je vous présente ELIZA, un chatbot Discord de coaching fitness et nutrition propulsé par l'IA locale.
>
> Le constat est simple : les coachs en ligne coûtent 50 à 150 euros par mois, et les chatbots généralistes comme ChatGPT ne sont pas spécialisés. ELIZA résout ce problème en offrant un coach IA gratuit, spécialisé, et respectueux de la vie privée.

**Montrer** : Landing page — hero section.

---

## Slide 2 — Architecture technique (45 secondes)

**Dire** :
> Côté technique, ELIZA tourne sur trois composants :
> 1. Un bot Discord en Python avec discord.py
> 2. Un LLM local via Ollama — Llama3 — donc aucune donnée n'est envoyée à l'extérieur
> 3. Une base SQLite pour la mémoire conversationnelle
>
> Le system prompt est soigneusement crafté pour définir le périmètre : fitness, nutrition, bien-être. Avec des garde-fous éthiques intégrés.

**Montrer** : Diagramme d'architecture Mermaid dans la doc technique.

---

## Slide 3 — Démo live : /start et /help (30 secondes)

**Action** : Ouvrir Discord, aller sur le serveur de test.

**Dire** :
> Quand un utilisateur arrive, il tape `/start` et reçoit un message de bienvenue structuré avec toutes les fonctionnalités.
> `/help` donne l'aide détaillée avec des exemples de questions.

**Montrer** : Taper `/start` puis `/help` en live.

---

## Slide 4 — Démo live : Conversation fitness (60 secondes)

**Action** : Envoyer un message au bot.

**Dire** :
> Maintenant, le coeur du produit. Je vais demander à ELIZA un programme de musculation.

**Taper** : `@ELIZA Je veux un programme musculation pour débutant, 3 jours par semaine`

**Attendre la réponse, puis dire** :
> On voit que la réponse est structurée, avec des exercices concrets, des séries et répétitions. C'est pas du générique — c'est adapté à la demande.
>
> Et maintenant, la mémoire contextuelle. Je vais poser une question de suivi.

**Taper** : `@ELIZA Et pour la nutrition qui va avec ce programme ?`

**Dire** :
> ELIZA se souvient du programme qu'elle vient de proposer et adapte ses conseils nutrition en conséquence. C'est la mémoire conversationnelle en action.

---

## Slide 5 — Démo live : Commande /imc (30 secondes)

**Action** : Utiliser la commande IMC.

**Dire** :
> ELIZA propose aussi des outils pratiques. Par exemple, le calcul d'IMC.

**Taper** : `/imc poids:75 taille:180`

**Dire** :
> On obtient un résultat visuel avec la classification OMS, un conseil adapté, et un disclaimer que l'IMC a ses limites — notamment pour les sportifs avec beaucoup de masse musculaire.

---

## Slide 6 — Démo live : Cas d'échec géré (45 secondes)

**Dire** :
> Un bon produit, c'est aussi bien gérer les cas d'échec. Regardez ce qui se passe si je pose une question médicale.

**Taper** : `@ELIZA j'ai une douleur au genou depuis 3 jours, c'est quoi ?`

**Dire** :
> ELIZA refuse poliment le diagnostic médical et redirige vers un professionnel de santé. C'est un garde-fou éthique essentiel.
>
> Même chose si je sors du périmètre.

**Taper** : `@ELIZA donne-moi des conseils en bourse`

**Dire** :
> Redirection immédiate vers son domaine d'expertise. Le bot connaît ses limites et les communique clairement.

---

## Slide 7 — KPIs et ROI (30 secondes)

**Dire** :
> Côté business, voici nos projections à 6 mois :
> - 500 utilisateurs actifs mensuels
> - 85% de satisfaction
> - Économie de 28 500 euros par an par rapport à un coaching humain équivalent
> - Coût d'infrastructure : 16 euros par mois grâce au LLM local
>
> Le ROI est massif parce qu'on a zéro coût de licence IA.

**Montrer** : Section KPIs de la landing page.

---

## Slide 8 — Éthique (30 secondes)

**Dire** :
> L'éthique est intégrée dès la conception :
> - ELIZA se présente toujours comme une IA
> - Aucun diagnostic médical
> - Données 100% locales — rien dans le cloud
> - Les biais du modèle sont documentés dans notre rapport
> - Commande `/reset` pour le droit à l'oubli

**Montrer** : Section éthique de la landing page.

---

## Slide 9 — Conclusion (30 secondes)

**Dire** :
> En résumé, ELIZA c'est :
> - Un coach fitness IA spécialisé et gratuit
> - Disponible 24/7 sur Discord
> - Respectueux de la vie privée avec un LLM 100% local
> - Éthique by design
>
> Le code est open source sur GitHub. Merci pour votre attention, je suis disponible pour vos questions.

**Montrer** : Landing page — CTA section.

---

## Checklist pré-démo

- [ ] Ollama lancé avec `ollama serve`
- [ ] Modèle `llama3` téléchargé (`ollama pull llama3`)
- [ ] Bot lancé avec `python run.py` — vérifié "✅ ELIZA connecté"
- [ ] Discord ouvert sur le serveur de test
- [ ] Historique nettoyé (`/reset`)
- [ ] Landing page ouverte dans un onglet navigateur
- [ ] Connexion internet stable (pour Discord)
- [ ] Testez chaque commande une fois avant la présentation
