"""A tiny Discord slash-command bot.

Free to use, not open source, provided as-is.
By Anthony W. Ford, Jr. (Tony Ford) & AI Team
"""

import os
import sys

import discord
from discord.ext import commands

# If python-dotenv is installed, load a local .env file automatically.
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class HelloBot(commands.Bot):
    async def setup_hook(self):
        """Register slash commands when the bot starts."""
        guild_id = os.environ.get("DISCORD_GUILD_ID", "").strip()
        if guild_id:
            guild = discord.Object(id=int(guild_id))
            self.tree.copy_global_to(guild=guild)
            synced = await self.tree.sync(guild=guild)
            where = f"server {guild_id}"
        else:
            synced = await self.tree.sync()
            where = "globally"

        print(f"Synced {len(synced)} command(s) {where}.")


intents = discord.Intents.default()
bot = HelloBot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")


@bot.tree.command(name="hello", description="Say hello")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(
        f"Hello, {interaction.user.display_name}! Nice to meet you."
    )


def main():
    token = os.environ.get("DISCORD_TOKEN", "").strip()
    if not token:
        sys.exit(
            "No bot token found. Set the DISCORD_TOKEN environment variable "
            "or put it in a .env file. Never share your token."
        )
    bot.run(token)


if __name__ == "__main__":
    main()
