import os, datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from strategy import get_signal
from risk import calculate_lot
import config

TOKEN = os.getenv("BOT_TOKEN")

def trading_time():
    hour = datetime.datetime.utcnow().hour
    return config.TRADING_START <= hour <= config.TRADING_END

async def xau(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not trading_time():
        await update.message.reply_text("⏰ Di luar jam trading XAUUSD")
        return

    try:
        balance = float(context.args[0])
    except:
        balance = 50  # default

    sig_m5, price = get_signal("5m")
    sig_m15, _ = get_signal("15m")

    if sig_m5 == sig_m15 and sig_m5 in ["BUY", "SELL"]:
        lot = calculate_lot(balance, config.RISK_PERCENT, config.SL_PIPS)

        if sig_m5 == "BUY":
            sl = price - (config.SL_PIPS / 10)
            tp = price + (config.TP_PIPS / 10)
        else:
            sl = price + (config.SL_PIPS / 10)
            tp = price - (config.TP_PIPS / 10)

        text = f"""
🔥 XAUUSD SIGNAL (PRO)

TF Confirm : M5 + M15
Signal     : {sig_m5}
Entry      : {round(price,2)}
SL         : {round(sl,2)}
TP         : {round(tp,2)}

Balance    : ${balance}
Risk       : {config.RISK_PERCENT}%
Lot        : {lot}
"""
    else:
        text = "⏳ No valid setup (WAIT)"

    await update.message.reply_text(text)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("xau", xau))
app.run_polling()