import discord
import requests
import time
import random
import asyncio

flips = ["head", "tail"]
bets = [200, 600, 1800, 5400, 16200, 48600]
t = [15,16,17,18,19,20]
black = ["captcha", "human", "real", "verify", "please", "complete", "ban"]

token = "MTUxNDU5MTI0NjQwNzE3MjExNw.Gslfsh.N1_K07Sff623g7vHjWhdEz0_Fl-wEkKTrGdEOs"

requrl = ["https://discord.com/api/v9/channels/1514590154839556267/messages", "https://discord.com/api/v9/channels/1514655406151176322/messages", "https://discord.com/api/v9/channels/1514655429811240990/messages", "https://discord.com/api/v9/channels/1514655455488507924/messages"]

authforpersonal = "MTUxNDU4OTMwNTA1NjUyNjUyOA.GViqPk.o60-ptOvvTi4imB5Z2IKJ9NDH0WcPiamchxrps"

win_event = asyncio.Event()
stop_event = asyncio.Event()

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)




#send message to div
def sendMessageToDiv(message):
    requests.post(
        "https://discord.com/api/v9/channels/1514632151075651718/messages",
        headers={"Authorization": authforpersonal},
        json={"content": message}
    )


#function to send message
def sendMessage(message):
    channel = random.choice(requrl)
    typing = channel.replace("messages", "typing")
    requests.post(
        typing,
        headers={"Authorization": authforpersonal}
    )
    requests.post(
        channel,
        headers={"Authorization": authforpersonal},
        json={"content": message}
    )

def contains_blackListed_word(content):
    content = content.lower()
    return any(word.lower() in content for word in black)

#checking for blacklisted words in messages sent by bots, if found stop the script
@client.event
async def on_message(message):
    if message.author.bot and contains_blackListed_word(message.content):
        print(f"black listed word detected : {message.content}")
        sendMessageToDiv(f"black listed word detected : {message.content}")
        stop_event.set()





@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    channel = client.get_channel(1514590154839556267)
    await channel.send("i am alive")
    client.loop.create_task(background_task())




@client.event
async def on_message_edit(before, after):

    content = after.content.lower()

    if contains_blackListed_word(content):
        print(f"black listed word detected : {after.content}")
        stop_event.set()
        return

    if(after.author.display_name == "OwO" and "you won" in after.content):
        win_event.set()

async def background_task():
    while not stop_event.is_set():
        win_event.clear()
        i = 0
        while not win_event.is_set() and not stop_event.is_set():
            if i>= len(bets):
                print("All bets exhausted, starting new round")
                break
            
            sendMessage(f"owo cf {random.choice(flips)} {bets[i]}")

            try:
                await asyncio.wait_for(win_event.wait(), timeout=random.choice(t))
            except asyncio.TimeoutError:
                i += 1
                print("No win detected, increasing bet")
        if win_event.is_set():
            print("Win detected, starting new round")

        if stop_event.is_set():
            print("Stopping script due to blacklisted word detection")
            return
        await asyncio.sleep(random.choice(t))




client.run(token)


