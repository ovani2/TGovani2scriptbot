import asyncio
from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from aiogram.types import BotCommand

dp = Dispatcher()

async def set_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="Start the bot"),
        BotCommand(command="help", description="Show available commands"),
        BotCommand(command="stealscript", description="Main Hub scripts"),
        BotCommand(command="desync", description="Desync scripts"),
        BotCommand(command="instantsteal", description="Instant Steal script"),
        BotCommand(command="fpsdevourer", description="FPS Lagger script"),
        BotCommand(command="apspammer", description="Admin Panel Spammers"),
        BotCommand(command="instantblock", description="Instant Block script"),
        BotCommand(command="pvpscripts", description="PVP Helper scripts"),
        BotCommand(command="supexec", description="Executor status"),
        BotCommand(command="rules", description="Bot rules"),
        BotCommand(command="about", description="About this bot"),
    ]
    await bot.set_my_commands(commands)
    
BOT_TOKEN = "8112761387:AAG3v7dSHhqn8QN8MTP9yzszHx3TFfLuENE"

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        f"Hello, {html.bold(message.from_user.full_name)}! 👋\n"
        f"Welcome to the Script Repository. Use /help to see all commands."
    )

@dp.message(Command("instantblock"))
async def instantblock_script(message: Message) -> None:
    # Command for Instant Block script 
    text = (
        f"🚫 {html.bold('INSTANT BLOCK')}\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n\n"
        f"🔹 {html.bold('Instant Block')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/sabscripts063-cloud/Kdml-Not-Me/refs/heads/main/BlockPlayer\"))()</code>\n\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
        f"💡 {html.italic('Tip: Tap the code to copy it instantly!')}"
    )
    await message.answer(text)

@dp.message(Command("pvpscripts"))
async def pvp_scripts(message: Message) -> None:
    # Command for PVP specific scripts 
    text = (
        f"⚔️ {html.bold('PVP SCRIPTS')}\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n\n"
        f"🔹 {html.bold('ASTREX HELPER [PVP]')}\n"
        f"<code>loadstring(game:HttpGet(\"https://github.com/ItsJamessYT/Astrex/raw/refs/heads/main/Helper.lua\"))()</code>\n\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
    )
    await message.answer(text)

@dp.message(Command("apspammer"))
async def apspammer_scripts(message: Message) -> None:
    text = (
        f"📢 {html.bold('ADMIN PANEL SPAMMER')}\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n\n"
        f"🔸 {html.bold('Admin Panel Chat Spammer')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/K99alsGtxo/VERX-AP-SPAMMER/refs/heads/main/verxisdagoat\", true))()</code>\n\n"
        f"🔸 {html.bold('Tokinu AP Spammer')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/Tokinu/Admin-Spammer/refs/heads/main/Tokinu\"))()</code>\n\n"
        f"🔸 {html.bold('XD AP SPAMMER')}\n"
        f"<code>loadstring(game:HttpGet(\"https://pastefy.app/aet8bp16/raw\"))()</code>\n\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
    )
    await message.answer(text)

@dp.message(Command("fpsdevourer"))
async def fpsdevourer_script(message: Message) -> None:
    text = (
        f"📉 {html.bold('FPS DEVOURER / LAGGER')}\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n\n"
        f"⚠️ {html.bold('Xlsqr Lagger')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/giunnalunna-eng/Xlsqrlagger/refs/heads/main/XlsqrFpsKiller\"))()</code>\n\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
    )
    await message.answer(text)

@dp.message(Command("instantsteal"))
async def instantsteal_script(message: Message) -> None:
    text = (
        f"💨 {html.bold('INSTANT STEAL SCRIPT')}\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n\n"
        f"🔹 {html.bold('Quesaid Instant Steal')}\n"
        f"<code>loadstring(game:HttpGet(\"https://api.luarmor.net/files/v4/loaders/9f36032d5d93c469e6bdc062f6853fa0.lua\"))()</code>\n\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
    )
    await message.answer(text)

@dp.message(Command("desync"))
async def desync_scripts(message: Message) -> None:
    text = (
        f"🌀 {html.bold('DESYNC SCRIPTS COLLECTION')}\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n\n"
        f"🔴 {html.bold('Corrupted Hub Desync')}\n"
        f"<code>loadstring(game:HttpGet(\"https://gist.githubusercontent.com/corruptedhub901/d9198a32ccb024d3a709fc79181d45af/raw/e07bf6acc7f5e411e98f40f49c947bc5aaea9dbb/CorruptedDesync\"))()</code>\n\n"
        f"⚪️ {html.bold('Quesaid No Tool Desync')}\n"
        f"<code>loadstring(game:HttpGet(\"https://api.luarmor.net/files/v3/loaders/67b30f70171068a03119225ccb621516.lua\"))()</code>\n\n"
        f"🐝 {html.bold('Buzz Desync')}\n"
        f"<code>loadstring(game:HttpGet(\"https://pastefy.app/xmZM93qz/raw\"))()</code>\n\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
    )
    await message.answer(text)

@dp.message(Command("stealscript"))
async def stealscript(message: Message) -> None:
    text = (
        f"🚀 {html.bold('STEAL SCRIPTS COLLECTION')}\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n\n"
        
        f"🔹 {html.bold('Nameless Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/ily123950/Vulkan/refs/heads/main/Tr\"))()</code>\n\n"
        
        f"🔹 {html.bold('Chilli Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/tienkhanh1/spicy/main/Chilli.lua\"))()</code>\n\n"
        
        f"🔹 {html.bold('UCT Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/UCT-hub/main/refs/heads/main/stealabrainrot\"))()</code>\n\n"
        
        f"🔹 {html.bold('Overseas Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/Sam6129123/OverseasHub/refs/heads/main/MENU\"))()</code>\n\n"
        
        f"🔹 {html.bold('Ajjans Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://rawscripts.net/raw/Steal-a-Brainrot-Ajjan-script-52664\"))()</code>\n\n"
        
        f"⚡️ {html.bold('Thorium Speed Booster')}\n"
        f"<code>loadstring(game:HttpGet(\"https://api.luarmor.net/files/v4/loaders/497f00d012b12d3932e772e7ed0ea533.lua\"))()</code>\n\n"
        
        f"🛡 {html.bold('Base Protector (Xlsqr)')}\n"
        f"<i>Status: Insta leave if on base</i>\n"
        f"<code>loadstring(game:HttpGet(\"https://api.junkie-development.de/api/v1/luascripts/public/69b00de2e256ebce13ed272aba5ac7995488b156efa64d9b21d6f75fcdebaa3d/download\"))()</code>\n\n"
        
        f"⚔️ {html.bold('XLSQR Duels Script!')}\n"
        f"<code>loadstring(game:HttpGet(\"https://api.junkie-development.de/api/v1/luascripts/public/71b64e8a8d4a6fa2cfadc72b8f45a178114d685f6efe5b4ac44d05db67d0965f/download\"))()</code>\n\n"
        
        f"🔹 {html.bold('Kurd Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/Ninja10908/S4/refs/heads/main/Kurdhub\"))()</code>\n\n"
        
        f"🔹 {html.bold('Ugly Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://api.luarmor.net/files/v3/loaders/ac88f99f2b292242281d052a71f08a70.lua\"))()</code>\n\n"
        
        f"🔹 {html.bold('Cr1mson Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/Cr1msonFs/Main/refs/heads/main/Main.lua\"))()</code>\n\n"
        
        f"🔹 {html.bold('Lumi Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://rawscripts.net/raw/Steal-a-Brainrot-OP-STEAL-STUFF-43223\"))()</code>\n\n"
        
        f"🔹 {html.bold('Lemon Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://api.luarmor.net/files/v3/loaders/6d08fbf253529a4fefa32ff404bd5448.lua\"))()</code>\n\n"
        
        f"🔹 {html.bold('Lennranda Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://raw.githubusercontent.com/NovaHub9/NovaHub/main/lennranda.lua\"))()</code>\n\n"
        
        f"🔹 {html.bold('Ice Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://api.luarmor.net/files/v3/loaders/26a720688fde4907da845a1314a1ce5e.lua\"))()</code>\n\n"
        
        f"🔹 {html.bold('Miranda Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://pastefy.app/JJVhs3rK/raw\"))()</code>\n\n"
        
        f"🔹 {html.bold('Lennon Hub')}\n"
        f"<code>loadstring(game:HttpGet(\"https://rawscripts.net/raw/Steal-a-Brainrot-Lennon-hub-v5-52358\"))()</code>\n\n"
        
        f"❄️ {html.bold('Ice Hub 2')}\n"
        f"📝 {html.italic('Requirements: Flying Carpet • Private Server')}\n"
        f"<code>loadstring(game:HttpGet(\"https://api.luarmor.net/files/v3/loaders/a305d4fe821c1e02b8fdb34aa06c7408.lua\"))()</code>\n\n"
        
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
        f"💡 {html.italic('Tip: Click on the code to copy it!')}"
    )
    await message.answer(text)

@dp.message(Command("help"))
async def help_handler(message: Message) -> None:
    await message.answer(f"""
{html.bold("Commands List:")}
/start - Launch the bot
/help - Show available commands
/stealscript - Get main Hub scripts
/desync - Get Desync scripts
/instantsteal - Get Instant Steal script
/fpsdevourer - Get FPS Lagger script
/apspammer - Get Admin Panel Spammers
/instantblock - Get Instant Block script
/pvpscripts - Get PVP Helper scripts
/supexec - Check cheat support status
/rules - Read bot usage rules
/about - Info about this bot
""")

@dp.message(Command("supexec"))
async def supexec(message: Message) -> None:
    text = (
        f"🛠 {html.bold('Executor Support Status')}\n"
        f"⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯\n"
        f"🟢 Bunni, JJsploit, Valex, Seliware\n"
        f"🟡 Xeno, Solara (Possible bugs)\n"
    )
    await message.answer(text)

@dp.message(Command("rules"))
async def rules_handler(message: Message) -> None:
    await message.answer(f"📜 {html.bold('Bot Rules:')}\n1. Do not flood.\n2. Use scripts at your own risk.")

@dp.message(Command("about"))
async def about_handler(message: Message) -> None:
    await message.answer(f"🤖 {html.bold('About:')}\nRoblox Script Repository Bot v1.5.0")

@dp.message()
async def notcommand(message: Message):
    await message.answer("Unknown command! 🧐\nPlease type /help.")

async def main():
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())