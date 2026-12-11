"""
Commandes slash Discord — /start, /help, /reset, /imc.
Fonctionnalités métier intégrées directement dans les commandes.
"""

import discord
from discord import app_commands

from bot.memory import clear_history


def register_commands(tree: app_commands.CommandTree):
    """Enregistre toutes les commandes slash sur le CommandTree."""

    @tree.command(name="start", description="Démarre une conversation avec ELIZA")
    async def start(interaction: discord.Interaction):
        embed = discord.Embed(
            title="💪 Bienvenue ! Je suis ELIZA",
            description=(
                "Ta **coach fitness & nutrition** propulsée par l'IA !\n\n"
                "Je peux t'aider avec :\n"
                "• 🏋️ **Programmes d'entraînement** personnalisés\n"
                "• 🥗 **Plans nutrition** et conseils alimentaires\n"
                "• 📊 **Calcul d'IMC** et suivi d'objectifs\n"
                "• 💡 **Conseils récupération** et bien-être\n\n"
                "Pose-moi simplement ta question en message !\n"
                "Tape `/help` pour voir toutes mes commandes."
            ),
            color=0x00D166
        )
        embed.set_footer(
            text="⚠️ Je suis une IA — mes conseils ne remplacent pas un professionnel de santé."
        )
        await interaction.response.send_message(embed=embed)

    @tree.command(name="help", description="Affiche l'aide et les commandes disponibles")
    async def help_cmd(interaction: discord.Interaction):
        embed = discord.Embed(
            title="📖 Aide — ELIZA Coach Fitness",
            description="Voici ce que je peux faire pour toi :",
            color=0x5865F2
        )
        embed.add_field(
            name="💬 Conversation libre",
            value="Envoie-moi un message et je te réponds avec des conseils fitness/nutrition.",
            inline=False
        )
        embed.add_field(
            name="📋 Commandes",
            value=(
                "`/start` — Message de bienvenue\n"
                "`/help` — Cette aide\n"
                "`/reset` — Efface ton historique de conversation\n"
                "`/imc <poids> <taille>` — Calcule ton IMC (kg, cm)"
            ),
            inline=False
        )
        embed.add_field(
            name="💡 Exemples de questions",
            value=(
                "• *Donne-moi un programme musculation 3 jours/semaine*\n"
                "• *Qu'est-ce que je devrais manger avant le sport ?*\n"
                "• *Comment perdre du gras sans perdre du muscle ?*\n"
                "• *Propose-moi un plan repas 2000 kcal*"
            ),
            inline=False
        )
        embed.set_footer(
            text="⚠️ Je suis une IA — mes conseils sont généraux et ne remplacent pas un suivi professionnel."
        )
        await interaction.response.send_message(embed=embed)

    @tree.command(name="reset", description="Efface ton historique de conversation")
    async def reset(interaction: discord.Interaction):
        await clear_history(str(interaction.user.id))
        await interaction.response.send_message(
            "🔄 **Historique effacé !** On repart à zéro. Comment puis-je t'aider ?",
            ephemeral=True
        )

    @tree.command(name="imc", description="Calcule ton IMC (Indice de Masse Corporelle)")
    @app_commands.describe(poids="Ton poids en kg", taille="Ta taille en cm")
    async def imc(interaction: discord.Interaction, poids: float, taille: float):
        if poids <= 0 or taille <= 0:
            await interaction.response.send_message(
                "❌ Le poids et la taille doivent être des valeurs positives.", ephemeral=True
            )
            return

        taille_m = taille / 100
        bmi = poids / (taille_m ** 2)

        # Classification OMS
        if bmi < 18.5:
            categorie = "Insuffisance pondérale"
            couleur = 0xFFA500
            conseil = "Tu pourrais bénéficier d'un apport calorique plus élevé. Consulte un nutritionniste."
        elif bmi < 25:
            categorie = "Poids normal"
            couleur = 0x00D166
            conseil = "Excellent ! Maintiens tes bonnes habitudes alimentaires et sportives."
        elif bmi < 30:
            categorie = "Surpoids"
            couleur = 0xFFA500
            conseil = "Un rééquilibrage alimentaire et une activité régulière peuvent t'aider."
        else:
            categorie = "Obésité"
            couleur = 0xFF0000
            conseil = "Je te recommande de consulter un professionnel de santé pour un suivi adapté."

        embed = discord.Embed(
            title="📊 Résultat IMC",
            color=couleur
        )
        embed.add_field(name="Poids", value=f"{poids} kg", inline=True)
        embed.add_field(name="Taille", value=f"{taille} cm", inline=True)
        embed.add_field(name="IMC", value=f"**{bmi:.1f}**", inline=True)
        embed.add_field(name="Catégorie", value=categorie, inline=False)
        embed.add_field(name="💡 Conseil", value=conseil, inline=False)
        embed.set_footer(
            text="⚠️ L'IMC est un indicateur général — il ne prend pas en compte la masse musculaire."
        )
        await interaction.response.send_message(embed=embed)
