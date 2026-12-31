# CARE AI Discord Bot

CARE AI provides the `/ask` slash command and welcomes new members in a channel named `#welcome`.

## Deploy on Render
1. Create a Background Worker from this GitHub repository.
2. Set the root directory to `care-ai-discord-bot`.
3. Build command: `pip install -r requirements.txt`
4. Start command: `python bot.py`
5. Add environment variables:
   - `DISCORD_TOKEN`: your Discord bot token
   - `OPENAI_API_KEY`: your OpenAI API key
6. Select a paid worker plan and deploy.

## Discord settings
Enable **Server Members Intent** and **Message Content Intent** in Developer Portal > Bot.
The bot needs View Channels, Send Messages and Read Message History permissions.
Invite scopes: `bot` and `applications.commands`.

Never commit tokens or API keys. If a secret is exposed, regenerate it immediately.
OpenAI API billing is separate from a ChatGPT subscription.
