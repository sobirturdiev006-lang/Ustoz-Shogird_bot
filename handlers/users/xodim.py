from aiogram.dispatcher import FSMContext
from aiogram.types import Message, CallbackQuery
from loader import dp, bot
from states.xodim import XodimStates
from keyboards.inline.inline_buttons import verify_button
from data.config import ADMINS




@dp.message_handler(text="Xodim kerak")
async def xodim_start(message: Message, state: FSMContext):
    current_state = await state.get_state()
    if current_state is not None:
        await state.finish()
    await message.answer("Sherik topish uchun ariza berish\n\nHozir sizga birnecha savollar beriladi.\nHar biriga javob bering.\nOxirida agar hammasi to'g'ri bo'lsa, HA tugmasini bosing va arizangiz Adminga yuboriladi.")
#     await message.answer("Ism, familiyangizni kiriting?")
#     await XodimStates.fullName.set()
#
#
# @dp.message_handler(state=XodimStates.fullName)
# async def ish_joyi_yosh(message: Message, state: FSMContext):
#     await state.update_data({'fullName': message.text})
    await message.answer("🎓 Idora nomi?")
    await XodimStates.idora.set()


@dp.message_handler(state=XodimStates.idora)
async def xodim_idora(message: Message, state: FSMContext):
    await state.update_data({'idora': message.text})
    #
    username = message.from_user.username
    telegram = f"@{username}" if username else f"ID: {message.from_user.id}"
    await state.update_data({'telegram': telegram})
    #
    await message.answer("📚 Texnologiya:\n\nTalab qilinadigan texnologiyalarni kiriting?\nTexnologiya nomlarini vergul bilan ajrating. Masalan,\n\nJava, C++, C#")
    await XodimStates.texnologiya.set()


@dp.message_handler(state=XodimStates.texnologiya)
async def xodim_texnologiya(message: Message, state: FSMContext):
    await state.update_data({'texnologiya': message.text})
    await message.answer("📞 Aloqa: \n\nBog`lanish uchun raqamingizni kiriting?\nMasalan, +998 90 123 45 67")
    await XodimStates.aloqa.set()


@dp.message_handler(state=XodimStates.aloqa)
async def xodim_aloqa(message: Message, state: FSMContext):
    await state.update_data({'aloqa': message.text})
    await message.answer("🌐 Hudud: \n\nQaysi hududdansiz?\nViloyat nomi, Toshkent shahar yoki Respublikani kiriting.")
    await XodimStates.hudud.set()


@dp.message_handler(state=XodimStates.hudud)
async def xodim_hudud(message: Message, state: FSMContext):
    await state.update_data({'hudud': message.text})
    await message.answer("✍️Mas'ul ism sharifi?")
    await XodimStates.masul.set()


@dp.message_handler(state=XodimStates.masul)
async def xodim_masul(message: Message, state: FSMContext):
    await state.update_data({'masul': message.text})
    await message.answer("🕰 Murojaat qilish vaqti: \n\nQaysi vaqtda murojaat qilish mumkin?\nMasalan, 9:00 - 18:00")
    await XodimStates.murojaat_vaqti.set()


@dp.message_handler(state=XodimStates.murojaat_vaqti)
async def xodim_murojaat_vaqti(message: Message, state: FSMContext):
    await state.update_data({'murojaat_vaqti': message.text})
    await message.answer("👨🕰 Ish vaqtini kiriting?")
    await XodimStates.ish_vaqti.set()


@dp.message_handler(state=XodimStates.ish_vaqti)
async def xodim_ish_vaqti(message: Message, state: FSMContext):
    await state.update_data({'ish_vaqti': message.text})
    await message.answer("💰 Maoshni kiriting?")
    await XodimStates.maosh.set()


@dp.message_handler(state=XodimStates.maosh)
async def xodim_maosh(message: Message, state: FSMContext):
    await state.update_data({'maosh': message.text})
    await message.answer("‼️ Qo`shimcha ma`lumotlar?")
    await XodimStates.qoshimcha.set()


@dp.message_handler(state=XodimStates.qoshimcha)
async def xodim_qoshimcha(message: Message, state: FSMContext):
    await state.update_data({'qoshimcha': message.text})
    data = await state.get_data()
    text = (
        f"📛 Ism: {data['fullName']}\n"
        f"🏢 Idora: {data['idora']}\n"
        f"📚 Texnologiya: {data['texnologiya']}\n"
        f"🇺🇿 Telegram: {data['telegram']}\n"
        f"📞 Aloqa: {data['aloqa']}\n"
        f"🌐 Hudud: {data['hudud']}\n"
        f"✍️ Mas'ul: {data['masul']}\n"
        f"🕰 Murojaat vaqti: {data['murojaat_vaqti']}\n"
        f"🕰 Ish vaqti: {data['ish_vaqti']}\n"
        f"💰 Maosh: {data['maosh']}\n"
        f"‼️ Qo'shimcha: {data['qoshimcha']}\n"
    )
    await message.answer(text, reply_markup=verify_button)


@dp.callback_query_handler(state=XodimStates)
async def xodim_callback(query: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    text = (
        f"📛 Ism: {data['fullName']}\n"
        f"🏢 Idora: {data['idora']}\n"
        f"📚 Texnologiya: {data['texnologiya']}\n"
        f"🇺🇿 Telegram: {data['telegram']}\n"
        f"📞 Aloqa: {data['aloqa']}\n"
        f"🌐 Hudud: {data['hudud']}\n"
        f"✍️ Mas'ul: {data['masul']}\n"
        f"🕰 Murojaat vaqti: {data['murojaat_vaqti']}\n"
        f"🕰 Ish vaqti: {data['ish_vaqti']}\n"
        f"💰 Maosh: {data['maosh']}\n"
        f"‼️ Qo'shimcha: {data['qoshimcha']}\n"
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

