import discord
from discord.ext import commands
from discord import app_commands

TOKEN = "MTQ0MDgyMzcxOTMzMjI4NjYwNA.GSRzs_.RCMlX4CEZIVSB5CXqtDfh3Bfjvuit4ugx6UslI"
  # Sett inn tokenen din her

# -------- INTENTS --------
intents = discord.Intents.default()
intents.members = True
intents.message_content = True

# -------- BOT SETUP --------
class MyBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix="!",
            intents=intents
        )

    async def setup_hook(self):
        await self.tree.sync()
        print("Slash commands synced.")

bot = MyBot()

# -------- READY EVENT --------
@bot.event
async def on_ready():
    print(f"Bot online as {bot.user}")

# ======================================================
# /embed COMMAND
# ======================================================
@bot.tree.command(name="embed", description="Send a custom embed message")
@app_commands.describe(
    channel="Channel to send the embed",
    title="Embed title",
    description="Embed description",
    color="Embed color (hex, e.g. FF0000)"
)
async def embed(
    interaction: discord.Interaction,
    channel: discord.TextChannel,
    title: str,
    description: str,
    color: str
):
    try:
        embed_color = int(color, 16)
    except ValueError:
        await interaction.response.send_message(
            "Invalid color format. Use HEX (example: FF0000).",
            ephemeral=True
        )
        return

    embed = discord.Embed(
        title=title,
        description=description,
        color=embed_color
    )

    await channel.send(embed=embed)
    await interaction.response.send_message(
        "Embed sent successfully.",
        ephemeral=True
    )

AUTO_ROLE_NAME = "Member"  # Rollen som skal gis automatisk

@bot.event
async def on_member_join(member: discord.Member):
    # Finn rollen
    role = discord.utils.get(member.guild.roles, name=AUTO_ROLE_NAME)
    
    if role:
        await member.add_roles(role)
        print(f"Gave {role.name} til {member.name}")
    else:
        print(f"Fant ingen rolle som heter {AUTO_ROLE_NAME}")

# -------- RUN --------
bot.run(TOKEN)
