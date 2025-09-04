import psycopg2
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8083822286:AAEmP958hXzUXFyhgIayGsGDq16_i5d8png"

# Подключение к PostgreSQL
conn = psycopg2.connect(
    dbname="trading_bot",
    user="postgres",
    password="postgres",
    host="localhost",
    port="5432"
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Trading Bot активен!")

async def love(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Миша любит Катю!")

print("Проверка соединения с БД...")
try:
    cur = conn.cursor()
    cur.execute("SELECT 1;")
    print("Соединение с БД установлено!")
    cur.close()
except Exception as e:
    print("Ошибка подключения:", e)

# /signal → последняя сделка
async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cur = conn.cursor()
    cur.execute("""
        SELECT symbol, side, price, volume, created_at 
        FROM trades
        ORDER BY created_at DESC
        LIMIT 1;
    """)
    row = cur.fetchone()
    if row:
        pair, side, price, volume, created_at = row
        await update.message.reply_text(
            f"📈 Последняя сделка:\n"
            f"Пара: {pair}\n"
            f"Сторона: {side}\n"
            f"Цена: {price}\n"
            f"Объем: {volume}\n"
            f"Время: {created_at}"
        )
    else:
        await update.message.reply_text("Сделок пока нет.")
    cur.close()

# /balance → баланс из таблицы balances
async def balance(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cur = conn.cursor()
    cur.execute("""
        SELECT asset, amount
        FROM balances;
    """)
    rows = cur.fetchall()
    if rows:
        text = "💰 Баланс:\n" + "\n".join([f"{asset}: {amount}" for asset, amount in rows])
        await update.message.reply_text(text)
    else:
        await update.message.reply_text("Баланс не найден.")
    cur.close()

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("love", love))
    app.add_handler(CommandHandler("signal", signal))
    app.add_handler(CommandHandler("balance", balance))
    app.run_polling()
