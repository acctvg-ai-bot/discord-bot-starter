import os

import discord
from discord.ext import commands

TOKEN = os.environ.get("DISCORD_TOKEN")
if not TOKEN:
    raise SystemExit("Set the DISCORD_TOKEN environment variable first.")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.command()
async def ping(ctx):
    """Reply with the bot's latency."""
    await ctx.send(f"Pong! {round(bot.latency * 1000)} ms")


bot.run(TOKEN)
