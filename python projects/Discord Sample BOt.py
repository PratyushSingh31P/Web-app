import discord
from discord.ext import commands
import config 

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def onready():
print("Bot is ready.")


@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")


    bot.run(config.DICORD_TOKEN)