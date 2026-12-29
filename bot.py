import os
import anthropic
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

client = anthropic.Anthropic(api_key=os.environ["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"])
histories = {}  # chat တစ်ခုချင်းစီရဲ့ စကားဝိုင်းမှတ်တမ်း

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    history = histories.setdefault(chat_id, [])
    history.append({"role": "user", "content": update.message.text})
    history[:] = history[-20:]

    resp = client.messages.create(
        model="claude-sonnet-5-6",
        max_tokens=1024,
        system="You are a helpful assistant. Reply in the same language the user writes in.",
        messages=history,
    )
    reply = resp.content[0].text
    history.append({"role": "assistant", "content": reply})
    await update.message.reply_text(reply)

app = Application.builder().token(os.environ["9234907977:AAHtMX4f2PnnEiU8YB7pq-l96ze9tkKnXpk"]).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
app.run_polling()
