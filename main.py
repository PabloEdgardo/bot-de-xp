import discord
import os
from discord.ext import commands
from easy_pil import Editor, font, Canvas, load_image_async
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv('DISCORD_TOKEN')

bot = commands.Bot('*',intents=discord.Intents.all())

@bot.event
async def on_ready():
    print('oi')

@bot.command()
async def xp(ctx:commands.Context):
    XP = {'xp':20, 'xp required': 100}

    percent = (XP['xp']/ XP['xp required']) * 100

    bg = Canvas((800,220), color='#363636')
    bg = Editor(bg)

    avatar = await load_image_async(ctx.author.display_avatar.url)
    perfil = Editor(avatar).resize((160,160)).circle_image()
    bg.paste(perfil, (30,220//2-80))

    font1 = font.Font.poppins(size=40)
    bg.text((200,55), f"{ctx.author.name}",color='white', font=font1)

    bg.rectangle((220,110), width=500, height=50, outline='white')
    bg.bar((221,111), 499, 49, percent, fill='green')

    image = discord.File(bg.image_bytes, 'xp.png')

    await ctx.send(file=image)
bot.run(TOKEN)