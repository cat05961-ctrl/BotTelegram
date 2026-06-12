from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8810632130:AAEMQV1Ryg8zKdqmgvuzHcFD55b5n3sxiL0"
CHANNEL = "@ReallTimeTG"
PROMO = "SOSIVNKOQWOLNFIJ"
IP = "ReallTime.kitpvp.su"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎁 Получи награду!\n\n"
        f"📢 Подпишись: {CHANNEL}\n"
        f"🖥 IP: {IP}\n\n"
        "👉 /check"
    )

async def check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        user_id = update.effective_user.id
        chat = await context.bot.get_chat(CHANNEL)

        member = await context.bot.get_chat_member(chat.id, user_id)

        if member.status in ("member", "administrator", "creator"):
            await update.message.reply_text(f"✅ Промокод: {PROMO}\nIP: {IP}")
        else:
            await update.message.reply_text("❌ Ты не подписан")
    except:
        await update.message.reply_text("⚠ Ошибка проверки (бот должен быть админом канала)")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("check", check))

print("Bot started...")
app.run_polling()