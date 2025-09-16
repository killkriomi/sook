import asyncio
import logging

from aiogram import Bot
from aiogram import Dispatcher
from aiogram import types
from aiogram.filters import CommandStart, Command # для обработки стартового сообщения
from aiogram.utils import markdown #модуль для разметки сообщений, который упрощает написание кода
from aiogram.enums import ParseMode


from config import Settings # импорт токена




dp = Dispatcher()


@dp.message(CommandStart())  #обработка стартовой комманды
async def start_bot_command(message: types.Message):

    url = 'https://w7.pngwing.com/pngs/124/308/png-transparent-kalibrr-chatbot-metro-manila-software-developer-job-messenger-electronics-engineering-engineer.png'


    await message.answer(
        text=f"{markdown.hide_link(url)}Hello, {markdown.hbold(message.from_user.full_name)}!", #разметка текста через вариант HTML , а также в начале мы добаляем картинку через нулевой индекс, там где hide_link
        parse_mode=ParseMode.HTML,
        )

@dp.message(Command("help")) # обработка команды помощь
async def help_bot_command(message: types.Message):
   





   # делаем разметку для определенного сообщения
    
    text = markdown.text(
        markdown.markdown_decoration.quote("Я обычный эхо-бот."), # с помощью этого мы можем не экранировать специальные символы вручную
        markdown.text(
            "Отправь мне ",
            markdown.markdown_decoration.italic(
                markdown.text(
                    markdown.bold("сообщение"),
                    markdown.markdown_decoration.quote(" и отправлю тебе его в ответ!"),
                )
                
            ),
            markdown.underline("\nСкорее отправь мне его!"),
        ),
        sep="\n",
    )

    await message.answer(text=text, parse_mode=ParseMode.MARKDOWN_V2)



@dp.message(Command("code"))  # отправляет заранее заготовленный пайтон код
async def command_code_bot(message: types.Message):
    text= markdown.text(
        "Here's Python code",
        "",
        markdown.markdown_decoration.pre_language(
            markdown.text(
                "print('hello word!')",
                "",
                "def code_soon():\n    return 'bar",
                sep='\n',
            ),
            language="python",
        ),
        "And here's some JS:",
        "",
        markdown.markdown_decoration.pre_language(
            markdown.text(
                "console.log(hello word)",
                '\n',
                'function foo() {\n    return "bar"\n}',
                sep='\n',
            ),
            language="javascript",
        ),

        sep='\n',
    )

    await message.answer(text=text, parse_mode=ParseMode.MARKDOWN_V2)


@dp.message()
async def echo_message(message: types.Message):
   


    if message.text:
        await message.answer(
            text=message.text,
            entities=message.entities # добавляет разметку сообщений
            )
    
    try:
        await message.send_copy(chat_id=message.chat.id) # чтобы пользователь не отправил, бот отправит это в ответ, будь это фото, видео... и т.д
    except TypeError:
        await message.reply(text='Someting new 😁')







async def main():
    bot = Bot(token=Settings.BOT_TOKEN)
    

    logging.basicConfig(level=logging.INFO) # выдает информацию в терминал
    await dp.start_polling(bot) # делает запросы

if __name__ == "__main__":
    asyncio.run(main())
# это нужно для работы асинхронности