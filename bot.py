import discord
import requests
import json
import random
from discord.ext import commands
import asyncio
import csv
import os
CSV_FILE = 'user_data.cvs'#might not be the most efficent way to store the users in the channel info but it is the most familiar to me and is not meant for a very big server

waiting_for_reply = {}

#here the bot reads the file with the currency of each user( when a new user atempts to access their money it inicialize it with 1000 by default)
def load_user_data(): 
    user_data = {}
    if os.path.isfile(CSV_FILE):
        with open(CSV_FILE, mode='r', newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                user_id = row['user_id']
                currency = int(row['currency'])
                user_data[user_id] = {'currency': currency}
    return user_data

def display_user_currency(user_id):
     with open(CSV_FILE, mode='r', newline='') as f:
            user_id_str = str(user_id)
            if user_id_str not in user_data:
                  user_data[user_id_str] = {'currency': 1000}
            reader = csv.DictReader(f)
            for row in reader:
                  return int(row['currency'])

def save_user_data(user_data):
    with open(CSV_FILE, mode='w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['user_id', 'currency'])
        writer.writeheader()
        for user_id, data in user_data.items():
            writer.writerow({'user_id': user_id, 'currency': data['currency']})

user_data = load_user_data()#an empty user to asign the data of the user using the function

def add_currency(user_id, amount):#standar function to increase the currency
    user_id_str = str(user_id)
    if user_id_str not in user_data:
        user_data[user_id_str] = {'currency': 1000}
    user_data[user_id_str]['currency'] += amount
    save_user_data(user_data)

def remove_currency(user_id, amount): #standar function to reduce the currency(this function might me reduntant i could use the "add_currency" function with a negative number)
    user_id_str = str(user_id)
    if user_id_str not in user_data:
        user_data[user_id_str] = {'currency': 1000}
    user_data[user_id_str]['currency'] -= amount
    save_user_data(user_data)

def get_meme():#example function from the discord bot tutorial
  response = requests.get('https://meme-api.com/gimme')
  json_data = json.loads(response.text)
  return json_data['url']

class MyClient(discord.Client):
  async def on_ready(self):
    print('Logged on as {0}!'.format(self.user))

  async def on_message(self, message):
      if message.author == self.user:#to make sure the bot does not reply to itself
            return
      if message.content.startswith('$hello'):  
            await message.channel.send('Hello World!')
      elif message.content.startswith('$help'):  
            await message.channel.send('the available commands are: $hello , $magic8ball , $cuadratic, $wazaa, $slot, $money, $ineedmoney ')
      elif message.content.startswith('$meme'):  
            await message.channel.send(get_meme()) 
      elif message.content.startswith('$magic8ball'):#had to research a lot with lumi to know how to recive inpiut from the user 
            await message.channel.send('What is your question?')

            def check(m):
                return m.author == message.author and m.channel == message.channel

            try:
                # Wait for the user's reply
                reply = await self.wait_for('message', check=check, timeout=60.0)
                # Generate random response
                responses = [
                    'Yes - definitely.',
                    'It is decidedly so.',
                    'Without a doubt.',
                    'Reply hazy, try again.',
                    'Ask again later.',
                    'My sources say no.',
                    'Outlook not so good.',
                    'Very doubtful.'
                ]
                answer = random.choice(responses)
                await message.channel.send('Magic 8 Ball: ' + answer)
            except asyncio.TimeoutError:
                await message.channel.send('No answer received. Try again later.')
      elif message.content.startswith('$cuadratic'):
            await message.channel.send('Give me the first number = a')
            def check(m):
                return m.author == message.author and m.channel == message.channel
            try:
                  reply = await self.wait_for('message', check=check, timeout=60.0)
                  user_first_number = int(reply.content)
            except asyncio.TimeoutError:
                  await message.channel.send('No answer received. Try again later.')
            await message.channel.send('Give me the second number = b')
            try:
                  reply = await self.wait_for('message', check=check, timeout=60.0)
                  user_second_number = int(reply.content)
            except asyncio.TimeoutError:
                  await message.channel.send('No answer received. Try again later.')            
            await message.channel.send('Give me the third number = c')
            try:
                  reply = await self.wait_for('message', check=check, timeout=60.0)
                  user_third_number = int(reply.content)
            except asyncio.TimeoutError:
                  await message.channel.send('No answer received. Try again later.')
            r = user_second_number**2 + (-4)*user_first_number*user_third_number
            xmas = (((-1)*user_second_number)+(r**0.5))/2*user_first_number
            xmenos = (((-1)*user_second_number)-(r**0.5))/2*user_first_number
            await message.channel.send('The cuadratic formula to solve is: '+ str(user_first_number) +'x**2 + ' + str(user_second_number) + 'x + ' + str(user_third_number) + ' = 0')
            await message.channel.send('the two squares for the solution are :  ' + str(xmenos) + ' & ' + str(xmas))  
      elif message.content.startswith('$slot'):
            if display_user_currency(message.author) >= 10:
                  remove_currency(message.author, 10)
                  symbols = [ '🍒',' 🍇', '🍉', '7️⃣']
                  a = random.choices(symbols, k=3)
                  await message.channel.send(a[0]+ " | " + a[1]+ " | "+a[2])
                  if a[1] == symbols[0] and a[2] == symbols[0] and a[0] == symbols[0]:
                        await message.channel.send("congratz you win 20!!")
                        add_currency(message.author,20)
                  elif a[1] == symbols[1] and a[2] == symbols[1] and a[0] == symbols[1]:
                        await message.channel.send("congratz you win 30!!")
                        add_currency(message.author,30)
                  elif a[1] == symbols[2] and a[2] == symbols[2] and a[0] == symbols[2]:
                        await message.channel.send("congratz you win 40!!")
                        add_currency(message.author,40)
                  elif a[1] == symbols[3] and a[2] == symbols[3] and a[0] == symbols[3]:
                        await message.channel.send("Jackpot!!congratz you win 50!!")
                        add_currency(message.author,50)
                  else: 
                        await message.channel.send("Thanks for playing try again!")
            else:
                  await message.channel.send("not enought money!!")
      elif message.content.startswith('$wazaa'):
           await message.channel.send("Wazzzzaaaaaaa!")
      elif message.content.startswith('$money'):
           await message.channel.send("You currently have: " + str(display_user_currency(message.author)) + " moneyzzz")
      elif message.content.startswith('$ineedmoney'):
           add_currency(message.author,100)
           await message.channel.send("your wish is my command, have 100 moneyz")          


intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
GREETING_CHANNEL_ID = "channel id here"
@client.event
async def on_ready():
    print(f'Logged in as {client.user}')
    channel = client.get_channel(GREETING_CHANNEL_ID)
    if channel:
        await channel.send("Hello! I'm now online and ready to go! Type $help to see what commands i have available")
    else:
        print("Could not find the channel. Make sure the channel ID is correct.")

client.run('discord bot key here') 



