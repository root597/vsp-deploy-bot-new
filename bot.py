import discord
from discord.ext import commands
import docker
import random
import string

TOKEN = "PASTE_YOUR_DISCORD_BOT_TOKEN"
PREFIX = "1"
ADMIN_ID = 123456789012345678
HOST_IP = "YOUR_VPS_IP"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=PREFIX, intents=intents)

docker_client = docker.from_env()

def gen_pass():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=10))

def gen_port():
    return random.randint(20000, 45000)

PLANS = {
    "512": {"ram": "512m", "cpu": 50000},
    "1g": {"ram": "1g", "cpu": 100000},
    "2g": {"ram": "2g", "cpu": 200000},
}

@bot.event
async def on_ready():
    await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name="BloodNodes"))
    print("BloodNodes online")

@bot.command()
async def deploy(ctx, plan: str):
    if plan not in PLANS:
        await ctx.send("Invalid plan")
        return
    uid = ctx.author.id
    name = f"bloodnodes_{uid}"
    password = gen_pass()
    port = gen_port()
    try:
        docker_client.containers.run(
            "ubuntu:22.04",
            name=name,
            detach=True,
            tty=True,
            stdin_open=True,
            ports={"22/tcp": port},
            mem_limit=PLANS[plan]["ram"],
            cpu_quota=PLANS[plan]["cpu"],
            command=f"/bin/bash -c \"apt update && apt install -y openssh-server sudo && "
                    f"useradd -m user && echo 'user:{password}' | chpasswd && "
                    f"mkdir /var/run/sshd && /usr/sbin/sshd -D\""
        )
        await ctx.author.send(f"IP: {HOST_IP}\nPort: {port}\nUser: user\nPass: {password}")
        await ctx.send("VPS deployed. Check DM.")
    except:
        await ctx.send("VPS already exists")

@bot.command()
async def admindeploy(ctx, user: discord.Member, plan: str):
    if ctx.author.id != ADMIN_ID:
        return
    uid = user.id
    name = f"bloodnodes_{uid}"
    password = gen_pass()
    port = gen_port()
    docker_client.containers.run(
        "ubuntu:22.04",
        name=name,
        detach=True,
        tty=True,
        stdin_open=True,
        ports={"22/tcp": port},
        mem_limit=PLANS[plan]["ram"],
        cpu_quota=PLANS[plan]["cpu"],
        command=f"/bin/bash -c \"apt update && apt install -y openssh-server sudo && "
                f"useradd -m user && echo 'user:{password}' | chpasswd && "
                f"mkdir /var/run/sshd && /usr/sbin/sshd -D\""
    )
    await ctx.send("Admin deploy done")
    await user.send(f"IP: {HOST_IP}\nPort: {port}\nUser: user\nPass: {password}")

@bot.command()
async def start(ctx):
    try:
        docker_client.containers.get(f"bloodnodes_{ctx.author.id}").start()
        await ctx.send("Started")
    except:
        await ctx.send("Not found")

@bot.command()
async def stop(ctx):
    try:
        docker_client.containers.get(f"bloodnodes_{ctx.author.id}").stop()
        await ctx.send("Stopped")
    except:
        await ctx.send("Not found")

@bot.command()
async def delete(ctx):
    try:
        docker_client.containers.get(f"bloodnodes_{ctx.author.id}").remove(force=True)
        await ctx.send("Deleted")
    except:
        await ctx.send("Not found")

@bot.command()
async def admindelete(ctx, user: discord.Member):
    if ctx.author.id != ADMIN_ID:
        return
    docker_client.containers.get(f"bloodnodes_{user.id}").remove(force=True)
    await ctx.send("Admin delete done")

bot.run(TOKEN)