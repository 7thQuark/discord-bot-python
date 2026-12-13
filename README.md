# Discord bot in Python (Docker)

[← Back to all guides: It Works On My Container](https://github.com/7thQuark/it-works-on-my-container)

Build a Discord bot with `!ping` and `!roll` commands, using discord.py, running in Docker. You need Docker and a free Discord account.

**You'll end up with:**

```
discord-bot-python/
├── bot.py               # the bot
├── requirements.txt     # Python packages
├── Dockerfile           # how to build the image
├── docker-compose.yml   # runs the bot
├── .env                 # your bot token (never commit this)
└── .gitignore
```

## 1. Create the bot in Discord

1. Go to <https://discord.com/developers/applications> and click **New Application**.
2. Open the **Bot** tab. Click **Reset Token** and copy the token.
3. On the same tab, turn on **Message Content Intent** under *Privileged Gateway Intents*, and save.
4. Open **OAuth2 > URL Generator**. Tick scopes `bot`, then permissions **Send Messages** and **Read Message History**.
5. Open the generated URL and add the bot to your server.

## 2. Make the project folder

```bash
mkdir discord-bot-python && cd discord-bot-python
```

## 3. Python packages

Copy into **`requirements.txt`**:

```
discord.py>=2.3,<3
```

## 4. The bot

Replies to `!ping` and `!roll`. Without a real token it prints a clear message and exits instead of crashing.

Copy into **`bot.py`**:

```python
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
```

| Command | Does |
|---|---|
| `!ping` | Replies `pong` |
| `!roll` | Rolls a 6-sided die |
| `!roll 20` | Rolls a 20-sided die |

## 5. The Dockerfile

Copy into **`Dockerfile`**:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY bot.py .
CMD ["python", "-u", "bot.py"]
```

## 6. Docker Compose

Copy into **`docker-compose.yml`**:

```yaml
services:
  bot:
    build: .
    environment:
      DISCORD_TOKEN: ${DISCORD_TOKEN:-}
    restart: "no"
```

## 7. Your token

Paste the token from step 1. Copy into **``.env``**:

```
DISCORD_TOKEN=your-bot-token-here
```

Keep it out of git. Copy into **`.gitignore`**:

```
.env
__pycache__/
```

> This repo ships `.env.example`. Start with `cp .env.example .env`, then put your real token in `.env`. Never share the token.

## 8. Run it

```bash
docker compose up --build
```

Wait for `Logged in as ...`.

## 9. Try it

In any channel the bot can see, type `!ping` (it answers `pong`) and `!roll 20`.

No Discord server handy? Check that the code loads and that a missing token gives a clean error:

```bash
docker compose run --rm bot python -c "import bot; print('import ok')"
docker compose run --rm bot     # with the placeholder token: "Error: set DISCORD_TOKEN in .env"
```

## Stop and clean up

| Command | Does |
|---|---|
| `Ctrl+C` | Stop |
| `docker compose down` | Remove the container |
