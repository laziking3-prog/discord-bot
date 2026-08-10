import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

WELCOME_CHANNEL_ID = 1536288625157742652


@bot.event
async def on_ready():
    print(f"Bot online: {bot.user}")


@bot.event
async def on_member_join(member):
    channel = bot.get_channel(WELCOME_CHANNEL_ID)

    if channel:
        embed = discord.Embed(
            title="👋 Welcome to the server!",
            description=(
                f"Welcome {member.mention}! 🔥\n\n"
                "Have fun and good luck on Free Fire! 🎮"
            ),
            color=discord.Color.blue()
        )

        embed.set_thumbnail(url=member.display_avatar.url)

        await channel.send(embed=embed)


@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong!")


token = os.getenv("DISCORD_TOKEN")

if not token:
    raise ValueError("DISCORD_TOKEN is not configured.")

bot.run(token)
