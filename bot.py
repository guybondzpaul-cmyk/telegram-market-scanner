from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📊 Scanner du marché", callback_data="scanner")],
        [InlineKeyboardButton("📈 Analyse technique", callback_data="analyse")],
        [InlineKeyboardButton("📚 Formation trading", callback_data="formation")],
        [InlineKeyboardButton("ℹ️ Aide", callback_data="aide")]
    ]

    await update.message.reply_text(
        "🤖 BIENVENUE SUR MARKET SCANNER\n\n"
        "Votre assistant d'analyse des marchés.\n\n"
        "Choisissez une option :",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def boutons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "scanner":
        texte = (
            "📊 MARKET SCANNER\n\n"
            "Scanner prêt.\n"
            "Aucune donnée de marché connectée.\n"
            "Les signaux ne sont pas disponibles sans données réelles."
        )

    elif query.data == "analyse":
        texte = (
            "📈 ANALYSE TECHNIQUE\n\n"
            "Indicateurs disponibles pour l'analyse :\n"
            "• RSI\n"
            "• MACD\n"
            "• Moyennes mobiles\n"
            "• Support et résistance\n\n"
            "Une analyse nécessite des données de marché."
        )

    elif query.data == "formation":
        texte = (
            "📚 FORMATION TRADING\n\n"
            "RSI : mesure la dynamique du marché.\n"
            "MACD : aide à étudier les tendances.\n"
            "Support : zone où le prix peut rebondir.\n"
            "Résistance : zone où le prix peut ralentir."
        )

    else:
        texte = (
            "ℹ️ AIDE\n\n"
            "Utilisez les boutons du menu pour explorer "
            "les fonctions de Market Scanner."
        )

    await query.edit_message_text(texte)

def main():
    if not TOKEN:
        raise ValueError("Ajoutez TELEGRAM_TOKEN dans les variables d'environnement.")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(boutons))

    print("Market Scanner démarré !")
    app.run_polling()

if __name__ == "__main__":
    main()
        "Bienvenue sur Market Scanner ! 📊\n"
        "Votre bot est maintenant actif."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bienvenue ! Utilisez /start pour commencer."
    )

app = ApplicationBuilder().token("VOTRE_TOKEN_TELEGRAM").build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))

app.run_polling()
