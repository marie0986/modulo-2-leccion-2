import discord
from discord.ext import commands 
import random
import os

intents = discord.Intants.default()
intents.message_content = True

bot = commands.Bot(command_prefix="/", intents=intents)

TOKEN = "" #Es la llave del bot

@bot.command()
async def img(ctx):
    images = os.listdir("img")
    img_name = random.choice(images)
    
    with open (f"img/{img_name}","rb") as img:
        picture = discord.file(img)

        await ctx.send(file=picture)

@bot.command()
async def consejo(ctx):
    consejos= [
        "Para ayudar a tus padres a no gastar mucha luz y agua o otra cosa has lo siguente:"
        "no te tardes mucho bañandote"
        "no dejes las luces prendidas si no la vas a usar"
        "ayuda a tus padres a no gastar mucho"
        "ayudalos reduciendo los gastos"

    ]
    await ctx.send(random.choice(consejos))

bot.run()



