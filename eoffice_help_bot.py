from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# Step-by-step instructions
faq_data = {
    "intra eoffice": """📝 Steps to intra office receipt creation in eOffice:

1. Login: https://epalakkad.kerala.gov.in
2. Click 'efile'
3. Choose 'recieved letters'
4. choose 'intra eoffice then click diarise button below the action option at right side end'
5. choose 'tick all the documents you can see below the recieved documents option'
6. click ' ">>" this symbol move to all the document from left side to right'
7. choose 'all the document then click diarise button below'
8. left side you can see the uploaded document and right side mandatory data to be filled
9. letter refence number option you can see on right side that was not mandatory but you should fill it that because its will help your future search
10. after enter the deatils click generate and send button 
✅  then u can see a "TO" option, write the name of seat or person name min 3 letter then click send button you have succesfully send a receipt.
""",
    "digital signature": """🔐 Fix Digital Signature Issues:

1. Connect USB token
2. Install latest drivers: https://nicca.nic.in
3. Restart your browser
4. Try again to sign the file
""",
    "upload file": """📤 Upload a Document in eOffice:

1. Open the file/note sheet
2. Click 'Attach Document'
3. Choose your PDF or scanned file
4. Click 'Upload' and Save
""",
    "track file": """🔎 How to Track a File in eOffice:

1. Login to https://eoffice.gov.in
2. Click 'Track File'
3. Enter File Number or Subject
4. Click 'Search' to view file movement
""",
    "helpdesk": """📞 Contact Helpdesk:

- 📧 Email: support@eoffice.gov.in
- ☎ Phone: 1800-123-456
- Working Hours: 10 AM to 5 PM (Mon–Fri)
"""
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 Welcome to the eOffice Help Bot!\nType your question like:\n👉 'intra eoffice'\n👉 'upload file'\n👉 'digital signature'\nType /help to see sample queries."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "📋 Example Queries:\n"
        "- intra eoffice\n"
        "- digital signature\n"
        "- upload file\n"
        "- track file\n"
        "- helpdesk"
    )
    await update.message.reply_text(help_text)

async def handle_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text.lower()

    for keyword, answer in faq_data.items():
        if keyword in user_input:
            await update.message.reply_text(answer)
            return

    await update.message.reply_text(
        "🤔 Sorry, I didn’t understand.\nTry typing something like: 'intra eoffice' or 'upload file'."
    )

if __name__ == "__main__":
    import logging
    logging.basicConfig(level=logging.INFO)

    # 🔁 Replace this token with yours from BotFather
    app = ApplicationBuilder().token("8467935829:AAFE3Fs-pstVmFHMkN4Gs6rtYK52mlWcwpQ").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_query))

    print("🤖 Bot is running...")
    app.run_polling()

