# Hello Bot (Discord)

I made this as a tiny Discord bot in Python. It has one slash command, `/hello`, that greets the person who used it. It is a simple starting point if you want to run your own bot.

By Anthony W. Ford, Jr. (Tony Ford) & AI Team

## What it does

- Logs in as a Discord bot
- Registers a `/hello` slash command
- Replies with a short greeting using the person's display name

## How to install and use it

1. Create a bot in the Discord Developer Portal, invite it to your server, and copy the bot token. Your token is a secret. Never put it in the script, and never share it.
2. Install Python 3 and the Discord library:

```bash
python3 -m pip install -U discord.py
```

On Windows you can use `py -3 -m pip install -U discord.py`.

3. Set the token as an environment variable named `DISCORD_TOKEN`, or put it in a `.env` file in the same folder as the script:

```
DISCORD_TOKEN=paste_your_token_here
```

If you use a `.env` file, also install `python-dotenv`:

```bash
python3 -m pip install -U python-dotenv
```

You can set the token in the terminal instead:

```bash
# Linux and macOS
export DISCORD_TOKEN='paste_your_token_here'

# Windows Command Prompt
set DISCORD_TOKEN=paste_your_token_here

# Windows PowerShell
$env:DISCORD_TOKEN="paste_your_token_here"
```

4. Run the bot:

```bash
python3 hello_bot.py
```

If you set `DISCORD_GUILD_ID` to your server ID, the command is registered on that server right away. If you leave it unset, the command is registered globally, which can take a little longer to show up.

## Privacy notes

- The bot does not store messages or user lists.
- Keep your token private. Do not commit a `.env` file or paste the token into chat or into this repository.


## Credit and license

By Anthony W. Ford, Jr. (Tony Ford) & AI Team

This is free to use, but it is not open source. Anyone, including businesses, may use and share it free. You may not modify it for redistribution, make money or profit of any kind from it, or share it in or with paid content. It comes as-is with no promises, and I am not responsible for how people use or misuse it. The full terms are in the LICENSE file.

If you have an opinion or an idea for a future update, please open a GitHub Issue on this repository. I like hearing what would make it better.

