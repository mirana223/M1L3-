import discord
from M1L3.config import TOKEN
from ML4.random_think import gen_pass
from M1L3.emoji import emoji_olusturucu
from M1L3.emoji import yazi_tura

# ayricaliklar (intents) değişkeni botun ayrıcalıklarını depolayacak
intents = discord.Intents.default()
# Mesajları okuma ayrıcalığını etkinleştirelim
intents.message_content = True
# client (istemci) değişkeniyle bir bot oluşturalım ve ayrıcalıkları ona aktaralım
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'{client.user} olarak giriş yaptık.')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$merhaba'):
        await message.channel.send("Selam!")
    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001f642")
    elif message.content.startswith("&password"):
        await message.channel.send("rastgele şifreniz: "+gen_pass(10))    
    elif message.content.startswith("&emoji"):
        await message.channel.send("günlük emojiniz: "+emoji_olusturucu(1))
    elif message.content.startswith("&yazi tura"):
        await message.channel.send(yazi_tura())    
    else:
        await message.channel.send(message.content)

client.run(TOKEN)
