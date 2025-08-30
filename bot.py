from telegram import Update
from telegram.ext import Application, ChatJoinRequestHandler, ContextTypes

BOT_TOKEN = "8148194841:AAED7nGuRDt0Jpympc4f-s1BAb0Nx8aX5l4"

DOCUMENT_PATH = "Minato Vip injector_1.1.apk"

MSG1 = """↗️ HOW TOO USE MINATO INJECTOR HACK

STEP 1 📥
DOWNLOAD KRO HACK KO 

STEP 2 📥
REGISTER KRO OR YEE HH JBHE OPEN HOGA JB MERE REGISTER LINK SE ACCOUNT BNAOGE 

STEP 3 📥
DEPOSIT KRO USME AAPKE ACCORDING JITNA JADA KROGE UTNA JADA PROFIT HOGA 

STEP 4 📥
BANK ADD KRO OR MAST DAILY WITHDRAWAL KRO NUMBER PR KHEL KR"""

MSG2 = """💥 NUMBER HACK SURESHOT 💥
 
😮‍💨FOR MY VVIP MEMBERS 😮‍💨
(110% LOSS RECOVERY GURANTEE )

ONLY NUMBER SURESHOT PREDICTION  1ST IN TELEGRAM 

FOR HELP➡️ @NumberPredictorMinato

🔥 NUMBER HACK
✅𝗚𝗢 𝗪𝗜𝗡𝗚𝗢 𝗢𝗣𝗘𝗡 𝗛𝗔𝗖𝗞💚

FOR VIP GROUP ENTRY 
:- @NumberPredictorMinato ✅️"""

MSG3 = """CONTACT OUR ADMIN IF YOU FACE ANY ISSUE 
:- @NumberPredictorMinato ⭐
CONTACT OUR ADMIN FOR VIP GROUP ENTRY 
:- @NumberPredictorMinato ⭐"""

async def join_request(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_request = update.chat_join_request
    user_id = chat_request.from_user.id

    # Approve instantly
    await chat_request.approve()

    # DM instantly without delay
    try:
        await context.bot.send_message(chat_id=user_id, text=MSG1)
        await context.bot.send_document(chat_id=user_id, document=open(DOCUMENT_PATH, "rb"), caption=MSG2)
        await context.bot.send_message(chat_id=user_id, text=MSG3)

    except Exception as e:
        print("❌ Error sending DM:", e)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(ChatJoinRequestHandler(join_request))
    print("✅ Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
