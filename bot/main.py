"""
Point d'entrée du bot Discord ELIZA — Coach Fitness & Nutrition.
Gère la connexion Discord, les événements messages et les commandes slash.
"""

import sys
import io
import logging
import traceback

# Fix encodage console Windows (emojis dans les print)
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

# Logging pour debug
logging.basicConfig(level=logging.INFO, format="[%(asctime)s] %(levelname)s: %(message)s")
logger = logging.getLogger("eliza")

import discord
from discord import app_commands

from bot.config import DISCORD_TOKEN, BOT_NAME
from bot.llm import ask_llm
from bot.memory import init_db, save_message, get_history
from bot.commands import register_commands


# Configuration des intents Discord — tous activés
intents = discord.Intents.all()

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# Enregistrer les commandes UNE SEULE FOIS au démarrage (pas dans on_ready)
register_commands(tree)


@client.event
async def on_ready():
    """Initialise la DB et synchronise les commandes slash au démarrage."""
    try:
        logger.info("on_ready declenche - initialisation...")
        await init_db()
        logger.info("Base de donnees initialisee")

        await tree.sync()
        logger.info("Commandes slash synchronisees")

        print(f"[OK] {BOT_NAME} connecte en tant que {client.user}")
        print(f"     Serveurs : {len(client.guilds)}")
        for guild in client.guilds:
            print(f"     - {guild.name} (id: {guild.id})")

        await client.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.listening,
                name="/help | Coach Fitness"
            )
        )
        logger.info("Bot pret et operationnel!")
    except Exception as e:
        logger.error(f"Erreur dans on_ready: {e}")
        traceback.print_exc()


@client.event
async def on_message(message: discord.Message):
    """Traite les messages texte — envoie au LLM avec le contexte."""
    try:
        # Ignorer les messages du bot lui-même
        if message.author == client.user:
            return

        # Ignorer les messages qui ne mentionnent pas le bot et ne sont pas en DM
        is_dm = isinstance(message.channel, discord.DMChannel)
        is_mentioned = client.user in message.mentions

        # Debug: log tous les messages recus
        logger.info(f"Message recu de {message.author}: '{message.content[:50]}' | DM={is_dm} | Mentioned={is_mentioned}")

        if not is_dm and not is_mentioned:
            return

        logger.info("Message destine au bot - traitement...")

        # Nettoyer le message (retirer la mention du bot)
        user_message = message.content
        if client.user:
            user_message = user_message.replace(f"<@{client.user.id}>", "").strip()

        if not user_message:
            await message.reply("Pose-moi une question sur le fitness ou la nutrition !")
            return

        user_id = str(message.author.id)

        # Indicateur de frappe pendant le traitement
        async with message.channel.typing():
            # Récupérer l'historique conversationnel
            history = await get_history(user_id)
            logger.info(f"Historique recupere: {len(history)} messages")

            # Demander au LLM
            logger.info(f"Envoi au LLM: '{user_message[:80]}'")
            response = await ask_llm(history, user_message)
            logger.info(f"Reponse LLM recue: {len(response)} caracteres")

            # Sauvegarder dans la mémoire
            await save_message(user_id, "user", user_message)
            await save_message(user_id, "assistant", response)

        # Découper si la réponse dépasse la limite Discord (2000 caractères)
        if len(response) <= 2000:
            await message.reply(response)
        else:
            chunks = [response[i:i+1990] for i in range(0, len(response), 1990)]
            for chunk in chunks:
                await message.reply(chunk)

        logger.info("Reponse envoyee avec succes")

    except Exception as e:
        logger.error(f"Erreur dans on_message: {e}")
        traceback.print_exc()
        try:
            await message.reply(f"Desolee, une erreur est survenue : {str(e)[:200]}")
        except Exception:
            pass


def run():
    """Lance le bot Discord."""
    if not DISCORD_TOKEN:
        print("[ERREUR] DISCORD_TOKEN manquant ! Copie .env.example vers .env et ajoute ton token.")
        return
    logger.info(f"Demarrage de {BOT_NAME}...")
    client.run(DISCORD_TOKEN)


if __name__ == "__main__":
    run()
