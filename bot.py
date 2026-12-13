import os
import random
import sys

import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True  # also enable "Message Content Intent" in the Developer Portal

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}", flush=True)


@bot.command()
async def ping(ctx):
    await ctx.send("pong")


@bot.command()
async def roll(ctx, sides: int = 6):
    if sides < 2:
        await ctx.send("A die needs at least 2 sides.")
        return
    await ctx.send(f"You rolled a {random.randint(1, sides)} (d{sides})")


def main():
    token = os.environ.get("DISCORD_TOKEN", "")
    if not token or token == "your-bot-token-here":
        sys.exit("Error: set DISCORD_TOKEN in .env (see README).")
    try:
        bot.run(token)
    except discord.LoginFailure:
        sys.exit("Error: Discord rejected DISCORD_TOKEN. Check the value in .env.")


if __name__ == "__main__":
    main()
