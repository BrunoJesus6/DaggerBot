import logging
import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = os.getenv("BOT_PREFIX", "!")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN não foi definido no arquivo .env")

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("daggerheart_bot")


class DaggerBot(commands.Bot):
    async def setup_hook(self) -> None:
        await self.load_extension("src.cogs.daggerheart")
        logger.info("Extensões carregadas com sucesso.")


intents = discord.Intents.default()
intents.message_content = True

bot = DaggerBot(command_prefix=PREFIX, intents=intents, help_command=None)


@bot.event
async def on_ready() -> None:
    if bot.user is not None:
        logger.info("%s conectado com sucesso.", bot.user)


@bot.event
async def on_command_error(ctx: commands.Context, error: commands.CommandError) -> None:
    if isinstance(error, commands.CommandNotFound):
        return

    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("❌ Faltou informar um argumento obrigatório para esse comando.")
        return

    if isinstance(error, commands.BadArgument):
        await ctx.send("❌ Não consegui entender um dos argumentos informados.")
        return

    logger.exception("Erro ao executar comando: %s", error)
    await ctx.send("❌ Ocorreu um erro ao executar o comando.")


if __name__ == "__main__":
    bot.run(TOKEN)
