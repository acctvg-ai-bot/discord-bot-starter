# discord-bot-starter

Minimal discord.py bot with one command: `!ping`.

## Setup

1. Create an application and bot at https://discord.com/developers/applications and copy the bot token.
2. Install dependencies: `pip install -r requirements.txt`
3. Set the token as an environment variable and run:

```
export DISCORD_TOKEN=your-token-here
python main.py
```

The token is never stored in the code. On a host like FadeHost, set `DISCORD_TOKEN` in the app's environment variables and use `python main.py` as the start command.
