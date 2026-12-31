import os
import discord
from discord.ext import commands
from openai import OpenAI

DISCORD_TOKEN = os.environ["DISCORD_TOKEN"]
ai = OpenAI(
    api_key=os.environ["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

SYSTEM_PROMPT = """
You are CARE AI, the friendly assistant for CARE SMP Minecraft server.
Reply in the language and style the member uses; Roman Urdu is welcome.
Be concise, helpful and polite. Never claim you performed an action you did not.
Server IP: caresmp110.mcsh.gg
Website: https://caresmp.vercel.app/
Help with joining, basic Minecraft gameplay, rules and server questions.
For unknown server-specific answers, direct members to staff.
Never ask for passwords, Discord tokens or private credentials.
"""

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"CARE AI online as {bot.user}")

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="welcome")
    if channel:
        await channel.send(
            f"👑 Welcome {member.mention} to **CARE SMP**!\\n"
            "Read the rules and get ready to play.\\n"
            "🌐 Server IP: `caresmp110.mcsh.gg`\\n"
            "🔗 Website: https://caresmp.vercel.app/"
        )

@bot.tree.command(name="ask", description="Ask CARE AI a Minecraft or CARE SMP question")
async def ask(interaction: discord.Interaction, question: str):
    await interaction.response.defer(thinking=True)
    try:
        result = ai.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": question}
            ],
            max_tokens=700
        )
        answer = (result.choices[0].message.content or "").strip()
        answer = answer or "Sorry, I couldn't create an answer."
        await interaction.followup.send(answer[:1900])
    except Exception as exc:
        print(f"AI request failed: {exc}")
        await interaction.followup.send(
            "CARE AI is having a temporary issue. Please ask a staff member."
        )

bot.run(DISCORD_TOKEN)
