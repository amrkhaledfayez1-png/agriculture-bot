import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# ===================== الإعدادات الأساسية =====================
TOKEN = "8450186078:AAG4XlV_05f4QAe6FSx8-yLkMpJXtb9b5WA"

logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

# ===================== البيانات =====================
links = {
    "الفرقة الأولى": {
        "الترم الأول": {
            "ملخصات": "https://drive.google.com/drive/folders/19HQhPMteefIb0DWMBB3DgBNUHnu2aVYE?usp=drive_link",
            "امتحانات": "https://drive.google.com/drive/folders/108pXBhm8lVV4UN2mpol4T_e2skpeJ42B?usp=drive_link",
        },
        "الترم الثاني": {
            "ملخصات": "https://drive.google.com/drive/folders/1OL83wwqUdA6Ra4ntx--6KEN25s52bM9D?usp=drive_link",
            "امتحانات": "https://drive.google.com/drive/folders/1HvoTl7lEAxJzkue7LnE3tdbzdw_VV7--?usp=drive_link",
        },
    },
    "الفرقة الثانية": {
        "الترم الأول": {
            "ملخصات": "https://drive.google.com/drive/folders/1KoRw9kaAnvAP3K60t1Tues0ScEcb5TlL?usp=drive_link",
            "امتحانات": "https://drive.google.com/drive/folders/1Q4BsN3162C5-YeDRrk49-vDFHqOXrx5g?usp=drive_link",
        },
        "الترم الثاني": {
            "ملخصات": "https://drive.google.com/drive/folders/1JJVrSHkRSVo8gqBgWmuKGzPhcwVOtM1R?usp=drive_link",
            "امتحانات": "https://drive.google.com/drive/folders/1rmFUjADPIuCsxpbjBMam8Vp1lEWIrJ7e?usp=drive_link",
        },
    },
    "الفرقة الثالثة": {
        "الترم الأول": {
            "ملخصات": "https://drive.google.com/drive/folders/1-FJT8Y3M0GYLTOkwU1YwGXKcNPzlWN4u?usp=drive_link",
            "امتحانات": "https://drive.google.com/drive/folders/1LMceeBH6V7vuw8ELsGZP1SCDBJKpHx3E?usp=drive_link",
        },
        "الترم الثاني": {
            "ملخصات": "https://drive.google.com/drive/folders/1gcEynyh8O0UHWEe-SSW7Vl264K7YO5dn?usp=drive_link",
            "امتحانات": "https://drive.google.com/drive/folders/17tOdAUEgoXWKUv-LNBlkBpC8ZN9iht9E?usp=drive_link",
        },
    },
    "الفرقة الرابعة": {
        "الترم الأول": {
            "ملخصات": "https://drive.google.com/drive/folders/1Vq8rZc_YSBpeMcWAnQeP1SM_N_rtUtYj?usp=drive_link",
            "امتحانات": "https://drive.google.com/drive/folders/1EKn2fhn3cbcZSaCkV7wEGXNtnlqF57SF?usp=drive_link",
        },
        "الترم الثاني": {
            "ملخصات": "https://drive.google.com/drive/folders/1lB4n6eUSEi2r1dVPSvo01oZthD0X8qTL?usp=drive_link",
            "امتحانات": "https://drive.google.com/drive/folders/1RmWTQwC6X-yDPCtOfQrC3gh5rE7wtJFz?usp=drive_link",
        },
    },
}

# ===================== دوال التشغيل =====================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton(year, callback_data=year)] for year in links.keys()]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "👋 أهلًا وسهلًا بيك يا بشمهندس في بوت امتحانات وملخصات كلية الزراعة 🌿\n\n"
        "اختار الفرقة علشان نعرضلك المواد 👇",
        reply_markup=reply_markup,
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    data = query.data.split(" > ")
    if len(data) == 1:  # عرض الترمين
        year = data[0]
        keyboard = [
            [InlineKeyboardButton(term, callback_data=f"{year} > {term}")]
            for term in links[year].keys()
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(f"📘 اختار الترم من {year} 👇", reply_markup=reply_markup)

    elif len(data) == 2:  # عرض الملخصات والامتحانات
        year, term = data
        keyboard = [
            [InlineKeyboardButton(section, url=links[year][term][section])]
            for section in links[year][term].keys()
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(f"📚 ده محتوى {term} في {year} 👇", reply_markup=reply_markup)


def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()
