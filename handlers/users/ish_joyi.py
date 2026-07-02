from aiogram.dispatcher import FSMContext
from aiogram.types import Message, CallbackQuery
from loader import dp, bot
from states.ish_joyi import IshJoyiStates
from keyboards.inline.inline_buttons import verify_button
from data.config import ADMINS




@dp.message_handler(text="Ish joyi kerak")
async def ish_joyi_start(message: Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state is not None:
        await state.finish()
    await message.answer("Sherik topish uchun ariza berish\n\nHozir sizga birnecha savollar beriladi.\nHar biriga javob bering.\nOxirida agar hammasi to'g'ri bo'lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.")
    await message.answer("Ism, familiyangizni kiriting?")
    await IshJoyiStates.fullName.set()


@dp.message_handler(state=IshJoyiStates.fullName)
async def ish_joyi_fullname(message: Message, state: FSMContext):
    await state.update_data({'fullName': message.text})
    #
    username = message.from_user.username
    telegram = f"@{username}" if username else f"ID: {message.from_user.id}"
    await state.update_data({'telegram': telegram})
    #
    await message.answer("🕑 Yosh: \n\nYoshingizni kiriting:\nMasalan: 19 yosh")
    await IshJoyiStates.yosh.set()

@dp.message_handler(state=IshJoyiStates.yosh)
async def ish_joyi_yosh(message: Message, state: FSMContext):
    await state.update_data({'yosh': message.text})
    await message.answer("📚 Texnologiya:\n\nTalab qilinadigan texnologiyalarni kiriting?\nTexnologiya nomlarini vergul bilan ajrating. Masalan,\n\nJava, C++, C#")
    await IshJoyiStates.texnologiya.set()


@dp.message_handler(state=IshJoyiStates.texnologiya)
async def ish_joyi_texnologiya(message: Message, state: FSMContext):
    await state.update_data({'texnologiya': message.text})
    await message.answer("📞 Aloqa: \n\nBog`lanish uchun raqamingizni kiriting?\nMasalan, +998 90 123 45 67")
    await IshJoyiStates.aloqa.set()


@dp.message_handler(state=IshJoyiStates.aloqa)
async def ish_joyi_aloqa(message: Message, state: FSMContext):
    await state.update_data({'aloqa': message.text})
    await message.answer("🌐 Hudud: \n\nQaysi hududdansiz?\nViloyat nomi, Toshkent shahar yoki Respublikani kiriting.")
    await IshJoyiStates.hudud.set()


@dp.message_handler(state=IshJoyiStates.hudud)
async def ish_joyi_hudud(message: Message, state: FSMContext):
    await state.update_data({'hudud': message.text})
    await message.answer("💰 Narxi:\n\nTolov qilasizmi yoki Tekinmi?\nKerak bo`lsa, Summani kiriting?")
    await IshJoyiStates.narxi.set()


@dp.message_handler(state=IshJoyiStates.narxi)
async def ish_joyi_narxi(message: Message, state: FSMContext):
    await state.update_data({'narxi': message.text})
    await message.answer("👨🏻‍💻 Kasbi: \n\nIshlaysizmi yoki o`qiysizmi?\nMasalan, Talaba")
    await IshJoyiStates.kasbi.set()


@dp.message_handler(state=IshJoyiStates.kasbi)
async def ish_joyi_kasbi(message: Message, state: FSMContext):
    await state.update_data({'kasbi': message.text})
    await message.answer("🕰 Murojaat qilish vaqti: \n\nQaysi vaqtda murojaat qilish mumkin?\nMasalan, 9:00 - 18:00")
    await IshJoyiStates.murojaat_vaqti.set()


@dp.message_handler(state=IshJoyiStates.murojaat_vaqti)
async def ish_joyi_murojaat_vaqti(message: Message, state: FSMContext):
    await state.update_data({'murojaat_vaqti': message.text})
    await message.answer("🔎 Maqsad: \n\nMaqsadingizni qisqacha yozib bering.")
    await IshJoyiStates.maqsad.set()


@dp.message_handler(state=IshJoyiStates.maqsad)
async def ish_joyi_maqsad(message: Message, state: FSMContext):
    await state.update_data({'maqsad': message.text})
    data = await state.get_data()
    text = (
        f"👨‍💼 Xodim: {data['fullName']}\n"
        f"🕑 Yosh: {data['yosh']}\n"
        f"📚 Texnologiya: {data['texnologiya']}\n"
        f"🇺🇿 Telegram: {data['telegram']}\n"
        f"📞 Aloqa: {data['aloqa']}\n"
        f"🌐 Hudud: {data['hudud']}\n"
        f"💰 Narxi: {data['narxi']}\n"
        f"👨🏻‍💻 Kasbi: {data['kasbi']}\n"
        f"🕰 Murojaat qilish vaqti: {data['murojaat_vaqti']}\n"
        f"🔎 Maqsad: {data['maqsad']}\n"
    )
    await message.answer(text, reply_markup=verify_button)


@dp.callback_query_handler(state=IshJoyiStates)
async def ish_joyi_callback(query: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    text = (
        f"👨‍💼 Xodim: {data['fullName']}\n"
        f"🕑 Yosh: {data['yosh']}\n"
        f"📚 Texnologiya: {data['texnologiya']}\n"
        f"🇺🇿 Telegram: {data['telegram']}\n"
        f"📞 Aloqa: {data['aloqa']}\n"
        f"🌐 Hudud: {data['hudud']}\n"
        f"💰 Narxi: {data['narxi']}\n"
        f"👨🏻‍💻 Kasbi: {data['kasbi']}\n"
        f"🕰 Murojaat qilish vaqti: {data['murojaat_vaqti']}\n"
        f"🔎 Maqsad: {data['maqsad']}\n"
    )
    if query.data == "ha":
        for admin in ADMINS:
            await bot.send_message(admin, text=text)
        await query.message.delete()
        await query.message.answer("✅ Ma'lumotlaringiz adminga yuborildi!")
    elif query.data == "yoq":
        await query.message.delete()
        await query.message.answer("❌ Bekor qilindi.")
    await state.finish()
