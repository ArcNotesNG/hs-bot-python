# H&S BOT - FINAL + EASY LESSONS (BotFather + ManyBot) + PICTURE + LESSON TOGETHER + /admin + RECEIPT + ASK ADMIN
import os, json, random, requests, threading, time
from flask import Flask, request
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = str(os.getenv("ADMIN_TELEGRAM_ID", ""))
PAYSTACK_SECRET = os.getenv("PAYSTACK_SECRET_KEY")

app = Flask(__name__)

DB_FILE = "db.json"
DB = {"users": {}, "codes": {}, "payments": []}
if os.path.exists(DB_FILE):
    try:
        with open(DB_FILE) as f: DB = json.load(f)
    except: pass

def save_db():
    with open(DB_FILE, "w") as f: json.dump(DB, f, indent=2)

def make_code(prefix):
    chars = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"
    return prefix + "-" + "".join(random.choice(chars) for _ in range(4))

PICTURES = {
    1: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson1.jpg",
    2: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson2.jpg",
    3: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson3.jpg",
    4: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson4.jpg",
    5: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson5.jpg",
    6: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson6.jpg",
    7: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson7.jpg",
    8: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson8.jpg",
    9: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson9.jpg",
    10: "https://cdn.jsdelivr.net/gh/AcrNotesNG/hs-bot-python@main/lesson10.jpg",
}

LESSONS = {
 1: "STEP 1: What is a Bot?\n\nA bot is a robot inside Telegram that replies automatically, even when you are sleeping.\n\nExample: Customer sends /price, bot replies your price list immediately.\n\nYour Task: Think of ONE shop / church / school that needs a bot. Example: Hair shop, Food shop, Church.\n\nWrite it in your notebook. That will be your first customer.",
 2: "STEP 2: Create Your Bot with BotFather\n\n1. Open Telegram, search @BotFather\n2. Send /newbot\n3. BotFather asks Name: Give Name e.g. H&S Shop Bot\n4. BotFather asks Username: Give Username e.g. hs_shop_bot (must end with _bot)\n5. BotFather will give you a TOKEN (long secret key). COPY it! Keep it like your password.\n\nDo this NOW. Screenshot your Token and keep it safe.",
 3: "STEP 3: Connect Your Bot to ManyBot (No Code!)\n\nManyBot will make your bot reply WITHOUT any Python, WITHOUT Render, WITHOUT GitHub.\n\n1. Search @Manybot in Telegram\n2. Send /start\n3. Tap 'Add New Bot' / 'Create New Bot'\n4. ManyBot will ask for Token - PASTE the Token you copied from BotFather\n5. Tap Done.\n\nCongratulations! Your bot is now ALIVE! ManyBot is now the brain of your bot.",
 4: "STEP 4: Make Your Bot Reply - Welcome Message\n\n1. Go to your bot (the one you created)\n2. Send /start - ManyBot will show you Admin Menu\n3. Tap 'Custom Commands' / 'Add Command'\n4. Create Command: /start\n5. Type your Welcome Message: e.g. 'Welcome to H&S Shop! We sell... Tap /price to see price, /order to order.'\n6. Save.\n\nNow anyone who sends /start will get your Welcome message automatically!",
 5: "STEP 5: Add /help and /price Commands\n\nYour bot needs more commands. Let's add 2 more in ManyBot:\n\n1. In ManyBot Admin Menu, tap 'Add Command'\n2. Command: /price\n   Message: 'Our Price List: Hair - ₦5,000, Food - ₦3,000, etc. Put YOUR real prices.'\n3. Save.\n4. Add another: Command: /help\n   Message: 'How to use: Send /price to see price, /order to order, /contact to talk to us.'\n5. Save.\n\nYou just added 2 commands WITHOUT writing any code!",
 6: "STEP 6: Add Pictures + Auto-Reply\n\nPictures sell! Let's add a picture to your bot.\n\n1. In ManyBot, go to your /price command, tap Edit\n2. Tap Attach Picture / Photo, choose a picture of your product\n3. Save.\n4. Also turn ON 'Auto-Reply': In ManyBot Menu, tap 'Auto-Reply' / 'Auto Response', add words like 'hello', 'hi', 'price' - Bot will reply automatically when customer types those words.\n\nNow your bot replies with picture + text!",
 7: "STEP 7: Test Your Bot\n\n1. Open Telegram\n2. Search your bot username (e.g. @hs_shop_bot)\n3. Send /start - Does it reply Welcome?\n4. Send /price - Does it show Price + Picture?\n5. Send /help - Does it show Help?\n\nIf YES to all 3 - CONGRATULATIONS! You built your first bot WITHOUT code! 🎉\n\nIf NO, check: Did you paste correct Token in ManyBot? Did you Save each command? Send screenshot to Admin if it fails.",
 8: "STEP 8: Broadcast - Send Message to ALL Customers At Once\n\nThis is why shops will PAY you!\n\n1. In ManyBot Admin Menu, tap 'Broadcast' / 'Send to Subscribers'\n2. Type: 'Good Morning! New stock just arrived! Send /price to see.'\n3. Tap Send.\n\nManyBot will send that message to EVERYONE who has used your bot. One tap, 100 customers see it!\n\nThis is how shops make sales even when sleeping.",
 9: "STEP 9: How to Sell Your Bot - ₦100,000 Market Price\n\nYou can sell to:\n1. Churches - Daily verse + Announcement bot\n2. Shops - Price + Order bot\n3. Schools - Result / Announcement bot\n4. Restaurants - Menu + Order bot\n\nTell them: 'I can build a bot that replies to your customers 24/7, even when you are sleeping. It will show your price, take orders, and broadcast to all customers.'\n\nCharge: ₦50,000 to ₦100,000 for setup + ₦10,000 monthly for management.",
 10: "STEP 10: FINAL PROJECT - Build ONE Real Bot For A Real Customer\n\nYour Final Task:\n1. Find ONE real shop / church / school\n2. Create ONE bot for them using BotFather + ManyBot (NO code)\n3. Add /start, /price, /help + 1 picture\n4. Send screenshot of your bot working to Admin\n5. Admin will check and give you Certificate\n\nYou have finished! 🎉\n\nIf you want to build ANOTHER bot for another customer, pay ₦25,000 again for a new code. One code = One build.",
}

SIMPLE_LESSONS = {
 1: "SIMPLE VERSION - Step 1:\n\nA bot = A small robot in Telegram.\n\nYou talk to it, it talks back.\n\nLike: You say 'Hi', bot says 'Hi, welcome!'.\n\nThat's all. Nothing hard.",
 2: "SIMPLE VERSION - Step 2:\n\nBotFather = The father of all bots.\n\nGo to Telegram, type @BotFather.\n\nTell him /newbot.\n\nHe will ask name, you give name.\n\nHe will give you a secret key. That key is your TOKEN.\n\nKeep it like your password.",
 3: "SIMPLE VERSION - Step 3:\n\nManyBot = The brain that makes your bot talk, WITHOUT code.\n\nGo to @Manybot, send /start.\n\nTap Add New Bot.\n\nPaste your Token from BotFather.\n\nDone. Your bot is now alive!",
 4: "SIMPLE VERSION - Step 4:\n\nWelcome Message = What bot says first.\n\nIn ManyBot, tap Add Command.\n\nCommand: /start\nMessage: 'Welcome to my shop!'\n\nSave. Now bot will say Welcome to anyone.",
 5: "SIMPLE VERSION - Step 5:\n\nMore commands = More things bot can do.\n\n/price = Show price\n/help = Show help\n\nIn ManyBot, tap Add Command, type command, type message, Save.\n\nNo code. Just tapping!",
 6: "SIMPLE VERSION - Step 6:\n\nPicture = Photo of your product.\n\nIn ManyBot, edit your /price command, tap Attach Picture, choose photo.\n\nNow bot will send picture + price together.\n\nCustomers love pictures!",
 7: "SIMPLE VERSION - Step 7:\n\nTest = Check if it works.\n\nOpen Telegram, find your bot, send /start.\n\nIf bot replies 'Welcome', you passed!\n\nIf no reply, don't worry. Send screenshot to Admin, we will help you.",
 8: "SIMPLE VERSION - Step 8:\n\nBroadcast = Send one message to everybody at once.\n\nIn ManyBot, tap Broadcast, type message, Send.\n\nAll customers will get it. Like WhatsApp Broadcast, but for Telegram bot.",
 9: "SIMPLE VERSION - Step 9:\n\nSelling = Find someone who needs a bot.\n\nChurch needs daily verse.\nShop needs order bot.\n\nTell them: 'Your bot will work even when you are sleeping.'\n\nThey will pay you ₦100,000.",
 10: "SIMPLE VERSION - Step 10:\n\nFinal Project = Build ONE real bot.\n\nFind ONE shop, build bot for them using BotFather + ManyBot.\n\nSend screenshot to Admin.\n\nYou are now a Bot Builder!",
}

def get_keyboard(lesson_num):
    buttons = []
    if lesson_num == 10:
        buttons.append(InlineKeyboardButton("✅ I Finished - Get Certificate", callback_data="finished"))
    else:
        if lesson_num > 1:
            buttons.append(InlineKeyboardButton("⬅️ Back", callback_data=f"lesson_{lesson_num-1}"))
        if lesson_num < 10:
            buttons.append(InlineKeyboardButton(f"Next ➡️ Lesson {lesson_num+1}", callback_data=f"lesson_{lesson_num+1}"))
    second_row = [
        InlineKeyboardButton("🔁 I Don't Understand - Repeat", callback_data=f"repeat_{lesson_num}"),
        InlineKeyboardButton("📋 Menu", callback_data="menu")
    ]
    return InlineKeyboardMarkup([buttons, second_row])

def make_receipt_text(receipt):
    return f"🧾 H&S AI HUB - RECEIPT\n\nName: @{receipt.get('username','user')}\nType: {receipt.get('type','PRACTICAL')}\nAmount: ₦{receipt.get('amount',25000):,.0f}\nPayment ID: {receipt.get('paymentId','-')}\nCode: {receipt.get('code','-')}\nDate: {receipt.get('date','-')}\nStatus: APPROVED ✅\n\nKeep this receipt. One code = One build.\n\nSend /receipt anytime to see it again."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    uid = str(user.id)
    username = user.username or user.first_name or "user"
    if uid not in DB["users"]:
        DB["users"][uid] = {"id": uid, "username": username, "ebook": "FREE", "practical": "FREE", "usedCodes": [], "lesson": 0, "repeat_count": 0, "waiting_admin": False, "last_receipt": None}
        save_db()
    u = DB["users"][uid]
    u["waiting_admin"] = False
    save_db()
    if u.get("practical") == "UNLOCKED" and u.get("lesson", 0) > 0:
        await update.message.reply_text(f"Welcome back @{username} ❤️\n\nYou stopped at Lesson {u['lesson']}. Let's continue!\n\nSend /next to continue, or /lesson {u['lesson']} to repeat it.")
        return
    await update.message.reply_text(
        f"Welcome to H&S AI HUB ❤️🤖\n\nHi @{username}\n\nEbook: {u['ebook']}\nPractical: {u['practical']}\n\nCommands:\n/code YOUR-CODE - Unlock Practical\n/lesson 1 - Start Step 1\n/next - Continue to next step\n/repeat - Repeat lesson in simple English\n/receipt - Show your payment receipt\n/status - Check status")

async def status_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    u = DB["users"].get(uid, {"ebook": "FREE", "practical": "FREE", "lesson": 0})
    await update.message.reply_text(f"Your Status:\nEbook: {u['ebook']}\nPractical: {u['practical']}\nCurrent Lesson: {u.get('lesson',0)} / 10\n\nIf UNLOCKED, type /next to continue.\nSend /receipt to see your receipt.")

async def receipt_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    u = DB["users"].get(uid)
    if not u or not u.get("last_receipt"):
        pays = [p for p in DB["payments"] if str(p.get("telegramId")) == uid and p.get("status") == "APPROVED"]
        if not pays:
            await update.message.reply_text("❌ No receipt yet.\n\nYou have not paid / been approved yet.\n\nPay ₦25,000 on website, Admin will approve, then you will get receipt here.")
            return
        p = pays[-1]
        code_found = ""
        for code, c in DB["codes"].items():
            if c.get("paymentId") == p["id"]:
                code_found = code
                break
        receipt = {"username": u.get("username","user"), "type": p.get("type"), "amount": p.get("amount", 25000), "paymentId": p["id"], "code": code_found, "date": time.strftime("%d %b %Y")}
        u["last_receipt"] = receipt
        save_db()
    await update.message.reply_text(make_receipt_text(u["last_receipt"]))

async def admin_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if str(update.effective_user.id) != ADMIN_ID:
        await update.message.reply_text("❌ Only Admin.")
        return
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎟️ Generate Test Code", callback_data="admin_testcode")],
        [InlineKeyboardButton("💰 Pending Payments", callback_data="admin_pending")],
        [InlineKeyboardButton("📊 Total Users", callback_data="admin_stats")],
    ])
    await update.message.reply_text("👑 ADMIN MENU\n\nTap a button - No typing needed:", reply_markup=keyboard)

# --- FIXED: PICTURE + LESSON TOGETHER IN ONE MESSAGE ---
async def send_lesson(query_or_update, lesson_num, is_query=False):
    text = LESSONS[lesson_num]
    keyboard = get_keyboard(lesson_num)
    full_text = f"{text}\n\n---\nStep {lesson_num} of 10"
    local_file = f"lesson{lesson_num}.jpg"
    # Telegram caption max is 1024 chars. If lesson is short, put ALL in caption = 1 message.
    # If lesson is long, send PHOTO FIRST then TEXT right after - so picture is on top, with lesson.
    try:
        if os.path.exists(local_file):
            with open(local_file, "rb") as photo:
                if len(full_text) <= 1000:
                    if is_query:
                        try: await query_or_update.message.delete()
                        except: pass
                        await query_or_update.message.reply_photo(photo=photo, caption=full_text, reply_markup=keyboard)
                    else:
                        await query_or_update.message.reply_photo(photo=photo, caption=full_text, reply_markup=keyboard)
                    return
                else:
                    # Long lesson: Photo first (on top), then text below, but in correct order
                    if is_query:
                        try: await query_or_update.message.delete()
                        except: pass
                        await query_or_update.message.reply_photo(photo=photo, caption=f"📸 Lesson {lesson_num}")
                        await query_or_update.message.reply_text(full_text, reply_markup=keyboard)
                    else:
                        await query_or_update.message.reply_photo(photo=photo, caption=f"📸 Lesson {lesson_num}")
                        await query_or_update.message.reply_text(full_text, reply_markup=keyboard)
                    return
    except Exception as e:
        print(f"Photo+text failed for lesson {lesson_num}: {e}")
    # Fallback - no picture file
    if is_query:
        await query_or_update.edit_message_text(full_text, reply_markup=keyboard)
    else:
        await query_or_update.message.reply_text(full_text, reply_markup=keyboard)

async def lesson_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    u = DB["users"].get(uid)
    if not u or u.get("practical") != "UNLOCKED":
        await update.message.reply_text("❌ You need Practical first.\n\nPay ₦25,000, Admin sends you code, then send /code YOUR-CODE")
        return
    num = 1
    if context.args:
        try: num = int(context.args[0])
        except: num = 1
    if num < 1 or num > 10:
        await update.message.reply_text("Lessons are 1 to 10 only. Send /lesson 1")
        return
    u["lesson"] = num
    u["waiting_admin"] = False
    save_db()
    await send_lesson(update, num, is_query=False)

async def next_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    u = DB["users"].get(uid)
    if not u or u.get("practical") != "UNLOCKED":
        await update.message.reply_text("❌ Unlock Practical first with /code YOUR-CODE")
        return
    current = u.get("lesson", 0)
    nxt = 1 if current == 0 else min(current + 1, 10)
    u["lesson"] = nxt
    u["waiting_admin"] = False
    save_db()
    await send_lesson(update, nxt, is_query=False)

async def repeat_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.effective_user.id)
    u = DB["users"].get(uid)
    if not u or u.get("practical") != "UNLOCKED":
        await update.message.reply_text("❌ Unlock Practical first.")
        return
    num = u.get("lesson", 1)
    simple = SIMPLE_LESSONS.get(num, "Let me explain again.")
    await update.message.reply_text(f"{simple}\n\nType /next when you understand, or /repeat again if you still don't understand.")

async def code_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Send like this:\n/code HS-25K-A7B9")
        return
    code = context.args[0].strip().upper()
    uid = str(update.effective_user.id)
    username = update.effective_user.username or "user"
    if uid not in DB["users"]:
        DB["users"][uid] = {"id": uid, "username": username, "ebook": "FREE", "practical": "FREE", "usedCodes": [], "lesson": 0, "repeat_count": 0, "waiting_admin": False, "last_receipt": None}
    c = DB["codes"].get(code)
    if not c:
        await update.message.reply_text("❌ Wrong code."); return
    if c.get("used"):
        await update.message.reply_text("❌ Already used. One code = One build. Pay again for new code."); return
    if c.get("telegramId") and c.get("telegramId") != uid:
        await update.message.reply_text("❌ This code belongs to another person."); return
    if c.get("status") != "APPROVED":
        await update.message.reply_text("⏳ Waiting for Admin approval."); return
    c["used"] = True
    c["usedBy"] = uid
    DB["users"][uid]["practical"] = "UNLOCKED"
    DB["users"][uid]["usedCodes"].append(code)
    DB["users"][uid]["lesson"] = 1
    DB["users"][uid]["waiting_admin"] = False
    save_db()
    await update.message.reply_text("✅ Code accepted! Practical UNLOCKED.\n\nWe start from STEP 1 and go to STEP 10 continuously.\n\nTap below to start.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Start Step 1 ➡️", callback_data="lesson_1")]]))
    try: await context.bot.send_message(ADMIN_ID, f"🔔 Code USED: {code} by @{username} ({uid})")
    except: pass

async def testcode_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if str(update.effective_user.id) != ADMIN_ID:
        await update.message.reply_text("❌ Only Admin.")
        return
    code = make_code("HS-25K")
    DB["codes"][code] = {"code": code, "type": "PRACTICAL", "telegramId": "", "username": "", "status": "APPROVED", "used": False, "paymentId": "TEST"}
    save_db()
    await update.message.reply_text(f"✅ Test Code Created (OPEN - Any student can use):\n{code}\n\nNow ANY student can send:\n/code {code}")

async def approve_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if str(update.effective_user.id) != ADMIN_ID:
        await update.message.reply_text("❌ Only Admin."); return
    if not context.args:
        await update.message.reply_text("Use: /approve PAY_ID"); return
    pay_id = context.args[0]
    p = next((x for x in DB["payments"] if x["id"] == pay_id), None)
    if not p:
        await update.message.reply_text("Payment not found."); return
    if p["status"] == "APPROVED":
        await update.message.reply_text("Already approved."); return
    p["status"] = "APPROVED"
    prefix = "HS-25K" if p["type"] == "PRACTICAL" else "HS-10K"
    code = make_code(prefix)
    DB["codes"][code] = {"code": code, "type": p["type"], "telegramId": p["telegramId"], "username": p["username"], "status": "APPROVED", "used": False, "paymentId": pay_id}
    if p["telegramId"] not in DB["users"]:
        DB["users"][p["telegramId"]] = {"id": p["telegramId"], "username": p["username"], "ebook": "FREE", "practical": "FREE", "usedCodes": [], "lesson": 0, "repeat_count": 0, "waiting_admin": False, "last_receipt": None}
    if p["type"] == "EBOOK": DB["users"][p["telegramId"]]["ebook"] = "APPROVED"
    if p["type"] == "PRACTICAL": DB["users"][p["telegramId"]]["practical"] = "APPROVED_WAITING_CODE"
    receipt = {"username": p["username"], "type": p["type"], "amount": p.get("amount", 25000), "paymentId": pay_id, "code": code, "date": time.strftime("%d %b %Y %I:%M %p")}
    DB["users"][p["telegramId"]]["last_receipt"] = receipt
    save_db()
    try:
        await context.bot.send_message(p["telegramId"], f"🎉 Your {p['type']} payment APPROVED!\n\nYour ONE-TIME CODE:\n{code}\n\nSend:\n/code {code}\n\n---\n{make_receipt_text(receipt)}")
    except: pass
    await update.message.reply_text(f"✅ Approved {pay_id}\nCode {code} sent + Receipt sent to student.")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.text.startswith("/"):
        return
    uid = str(update.effective_user.id)
    u = DB["users"].get(uid)
    if not u:
        return
    if u.get("waiting_admin"):
        username = update.effective_user.username or update.effective_user.first_name or "user"
        lesson = u.get("lesson", 0)
        question = update.message.text
        u["waiting_admin"] = False
        save_db()
        try:
            await context.bot.send_message(ADMIN_ID, f"🙋 NEW QUESTION FROM STUDENT\n\nFrom: @{username} (ID: {uid})\nLesson: {lesson} / 10\n\nQuestion:\n{question}\n\n---\nTo reply, go to @{username} in Telegram and reply them directly.")
        except: pass
        await update.message.reply_text("✅ Your question has been sent to Admin! ❤️\n\nAdmin will reply you soon.\n\nTap below to go back to your lesson.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back to Lesson", callback_data=f"lesson_{lesson if lesson else 1}")]]))
        return
    await update.message.reply_text("I got your message ❤️\n\nIf you want to ask Admin a question, tap 'Ask Admin for Help' in your lesson, then type your question.\n\nOr send /lesson 1 to continue.")

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    uid = str(query.from_user.id)
    data = query.data
    if data.startswith("admin_"):
        if uid != ADMIN_ID:
            await query.edit_message_text("❌ Only Admin.")
            return
        if data == "admin_testcode":
            code = make_code("HS-25K")
            DB["codes"][code] = {"code": code, "type": "PRACTICAL", "telegramId": "", "username": "", "status": "APPROVED", "used": False, "paymentId": "TEST"}
            save_db()
            await query.message.reply_text(f"✅ Test Code Created (OPEN):\n{code}\n\nStudent sends:\n/code {code}")
            return
        if data == "admin_pending":
            pending = [p for p in DB["payments"] if p.get("status") == "PENDING_APPROVAL"]
            if not pending:
                await query.edit_message_text("✅ No pending payments.\n\nAll good!")
                return
            buttons = []
            text = "💰 Pending Payments:\n\n"
            for p in pending:
                text += f"• {p['id']} - @{p.get('username')} - ₦{p.get('amount')} - {p.get('type')}\n"
                buttons.append([InlineKeyboardButton(f"✅ Approve {p['id']} - @{p.get('username')}", callback_data=f"admin_approve_{p['id']}")])
            buttons.append([InlineKeyboardButton("⬅️ Back to Admin Menu", callback_data="admin_menu")])
            await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(buttons))
            return
        if data == "admin_menu":
            keyboard = InlineKeyboardMarkup([
                [InlineKeyboardButton("🎟️ Generate Test Code", callback_data="admin_testcode")],
                [InlineKeyboardButton("💰 Pending Payments", callback_data="admin_pending")],
                [InlineKeyboardButton("📊 Total Users", callback_data="admin_stats")],
            ])
            await query.edit_message_text("👑 ADMIN MENU\n\nTap a button - No typing needed:", reply_markup=keyboard)
            return
        if data == "admin_stats":
            total = len(DB["users"])
            unlocked = len([u for u in DB["users"].values() if u.get("practical") == "UNLOCKED"])
            codes_used = len([c for c in DB["codes"].values() if c.get("used")])
            await query.edit_message_text(f"📊 STATS\n\nTotal Users: {total}\nUnlocked Now: {unlocked}\nCodes Used: {codes_used}\nPayments: {len(DB['payments'])}", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data="admin_menu")]]))
            return
        if data.startswith("admin_approve_"):
            pay_id = data.replace("admin_approve_", "")
            p = next((x for x in DB["payments"] if x["id"] == pay_id), None)
            if not p:
                await query.edit_message_text("Payment not found.")
                return
            if p["status"] == "APPROVED":
                await query.edit_message_text("Already approved.")
                return
            p["status"] = "APPROVED"
            prefix = "HS-25K" if p["type"] == "PRACTICAL" else "HS-10K"
            code = make_code(prefix)
            DB["codes"][code] = {"code": code, "type": p["type"], "telegramId": p["telegramId"], "username": p["username"], "status": "APPROVED", "used": False, "paymentId": pay_id}
            if p["telegramId"] not in DB["users"]:
                DB["users"][p["telegramId"]] = {"id": p["telegramId"], "username": p["username"], "ebook": "FREE", "practical": "FREE", "usedCodes": [], "lesson": 0, "repeat_count": 0, "waiting_admin": False, "last_receipt": None}
            if p["type"] == "EBOOK": DB["users"][p["telegramId"]]["ebook"] = "APPROVED"
            if p["type"] == "PRACTICAL": DB["users"][p["telegramId"]]["practical"] = "APPROVED_WAITING_CODE"
            receipt = {"username": p["username"], "type": p["type"], "amount": p.get("amount", 25000), "paymentId": pay_id, "code": code, "date": time.strftime("%d %b %Y %I:%M %p")}
            DB["users"][p["telegramId"]]["last_receipt"] = receipt
            save_db()
            try:
                await context.bot.send_message(p["telegramId"], f"🎉 Your {p['type']} payment APPROVED!\n\nYour ONE-TIME CODE:\n{code}\n\nSend:\n/code {code}\n\n---\n{make_receipt_text(receipt)}")
            except: pass
            await query.edit_message_text(f"✅ Approved {pay_id}\nCode {code} sent + Receipt sent.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back to Admin Menu", callback_data="admin_menu")]]))
            return
        return
    u = DB["users"].get(uid)
    if not u or u.get("practical") != "UNLOCKED":
        await query.edit_message_text("❌ You need Practical first. Send /code YOUR-CODE")
        return
    if data == "menu":
        await query.edit_message_text(f"📋 Menu:\n/lesson 1 - Start\n/next - Continue\n/repeat - Repeat in simple English\n/receipt - Show receipt\n/status - Status\n\nYou are on Lesson {u.get('lesson',0)} of 10")
        return
    if data == "finished":
        u["lesson"] = 0
        u["practical"] = "FREE"
        u["repeat_count"] = 0
        u["waiting_admin"] = False
        save_db()
        await query.edit_message_text("🎉 Congratulations! You finished all 10 steps!\n\nSend screenshot of your bot to Admin for Certificate.\n\n🔒 Your Practical is now LOCKED again.\n\nWant to build another bot? Pay ₦25,000 again for a new code. One code = One build.\n\nSend /receipt to see your last receipt.")
        return
    if data == "ask_admin":
        u["waiting_admin"] = True
        save_db()
        await query.edit_message_text("🙋 Ask Admin for Help\n\nNo problem! Admin will help you one-by-one.\n\n👉 NOW TYPE YOUR QUESTION in the chat below and send it.\n\nExample: 'How much can I charge to build bots?'\n\nI will forward it to Admin immediately.", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back to Lesson", callback_data=f"lesson_{u.get('lesson',1)}")]]))
        return
    if data.startswith("repeat_"):
        num = int(data.split("_")[1])
        u["repeat_count"] = u.get("repeat_count", 0) + 1
        u["waiting_admin"] = False
        save_db()
        simple_text = SIMPLE_LESSONS.get(num, "Let me explain again in simple words.")
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Yes, I Understand Now - Next ➡️", callback_data=f"lesson_{min(num+1,10)}")],
            [InlineKeyboardButton("🔁 Still Don't Understand - Explain Again", callback_data=f"repeat_{num}")],
            [InlineKeyboardButton("🙋 Ask Admin for Help", callback_data="ask_admin")]
        ])
        await query.edit_message_text(f"{simple_text}\n\n---\nYou asked for repeat {u['repeat_count']} time(s). No problem, we will repeat until you understand. ❤️", reply_markup=keyboard)
        return
    if data.startswith("lesson_"):
        num = int(data.split("_")[1])
        u["lesson"] = num
        u["waiting_admin"] = False
        save_db()
        await send_lesson(query, num, is_query=True)

@app.route("/")
def home(): return "H&S Bot is running - Continuous Lessons"
@app.route("/health")
def health(): return "OK"
@app.route("/verify")
def verify():
    ref = request.args.get("reference")
    headers = {"Authorization": f"Bearer {PAYSTACK_SECRET}"}
    r = requests.get(f"https://api.paystack.co/transaction/verify/{ref}", headers=headers)
    data = r.json().get("data", {})
    if data.get("status") != "success": return "Payment failed."
    meta = data.get("metadata", {})
    pay_id = f"PAY_{int(time.time())}"
    DB["payments"].append({"id": pay_id, "ref": ref, "type": meta.get("type", "EBOOK"), "telegramId": str(meta.get("telegramId", "")), "username": meta.get("username", "user"), "amount": data.get("amount", 0)/100, "status": "PENDING_APPROVAL"})
    tid = str(meta.get("telegramId", ""))
    if tid and tid not in DB["users"]:
        DB["users"][tid] = {"id": tid, "username": meta.get("username"), "ebook": "FREE", "practical": "FREE", "usedCodes": [], "lesson": 0, "repeat_count": 0, "waiting_admin": False, "last_receipt": None}
    save_db()
    msg = f"💰 NEW PAYMENT\nType: {meta.get('type')}\nAmount: ₦{data.get('amount',0)/100}\nUser: @{meta.get('username')}\nPayment ID: {pay_id}\n\n/approve {pay_id}"
    requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json={"chat_id": ADMIN_ID, "text": msg})
    return "<h2>Payment Received ✅</h2><p>Waiting for Admin Approval.</p>"

def create_bot():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("status", status_cmd))
    application.add_handler(CommandHandler("receipt", receipt_cmd))
    application.add_handler(CommandHandler("admin", admin_cmd))
    application.add_handler(CommandHandler("code", code_cmd))
    application.add_handler(CommandHandler("lesson", lesson_cmd))
    application.add_handler(CommandHandler("next", next_cmd))
    application.add_handler(CommandHandler("repeat", repeat_cmd))
    application.add_handler(CommandHandler("again", repeat_cmd))
    application.add_handler(CommandHandler("testcode", testcode_cmd))
    application.add_handler(CommandHandler("approve", approve_cmd))
    application.add_handler(CallbackQueryHandler(button_handler))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
    return application

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    threading.Thread(target=lambda: app.run(host="0.0.0.0", port=port, use_reloader=False), daemon=True).start()
    print("Flask started, starting Bot in main thread...")
    bot_app = create_bot()
    bot_app.run_polling()
