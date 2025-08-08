import discord
from discord.ext import commands
import pystyle
from pystyle import Colors,Colorate
import asyncio 

intents = discord.Intents.all()  

bot = commands.Bot(command_prefix='!', intents=intents)
bot.remove_command('help')

@bot.event
async def on_ready():
    print(Colorate.Horizontal(Colors.purple_to_blue,"""
 ██████╗ ███╗   ███╗ █████╗ ██╗     ██╗         ██████╗  ██████╗ ████████╗
 ██╔══██╗████╗ ████║██╔══██╗██║     ██║         ██╔══██╗██╔═══██╗╚══██╔══╝
 ██║  ██║██╔████╔██║███████║██║     ██║         ██████╔╝██║   ██║   ██║   
 ██║  ██║██║╚██╔╝██║██╔══██║██║     ██║         ██╔══██╗██║   ██║   ██║   
 ██████╔╝██║ ╚═╝ ██║██║  ██║███████╗███████╗    ██████╔╝╚██████╔╝   ██║   
 ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝    ╚═════╝  ╚═════╝    ╚═╝   
"""))
    print(Colorate.Horizontal(Colors.purple_to_blue,f'[+] Connected as {bot.user.name} ({bot.user.id})'))



bot_token = "MTQwMzE0NjEwMjQ5NjI5NzAyMA.GFe2C8._H3wxcH8AYtsjMsRqB4hy23buhpWXy1NTx0Hjo" # Your bot token
whitelist_file = "wl.txt" # Whitelist file, don't touch
admin_user_id = 860545189857067088 # Owner discord ID




@bot.command(name='wl')
async def whitelist(ctx, user_id: int):

    if ctx.author.id != admin_user_id:
        embed = discord.Embed(
            title="WL Manager",
            description=f"""`❌` **You are not authorized to use this command.**
Only the `bot owner` can use this command.""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)
        return

    with open(whitelist_file, 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(user_id) in whitelist:
        embed = discord.Embed(
            title="WL Manager",
            description=f"""`✅` **User with ID `{user_id}` is already in the bot whitelist.**""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)
        return

    with open(whitelist_file, 'a') as file:
        file.write(str(user_id) + '\n')
        embed = discord.Embed(
            title="WL Manager",
            description=f"""`✅` **User with ID `{user_id}` has been successfuly added to the bot whitelist.**""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)


@bot.command(name='unwl')
async def unwhitelist(ctx, user_id: int):

    if ctx.author.id != admin_user_id:
        embed = discord.Embed(
            title="WL Manager",
            description=f"""`❌` **You are not authorized to use this command.**
Only the `bot owner` can use this command.""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)
        return

    with open(whitelist_file, 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(user_id) not in whitelist:
        embed = discord.Embed(
            title="WL Manager",
            description=f"""`❌` **User with ID `{user_id}` is not in the bot whitelist.**""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)
        return

    whitelist.remove(str(user_id))
    with open(whitelist_file, 'w') as file:
        file.write('\n'.join(whitelist))

    embed = discord.Embed(
        title="WL Manager",
        description=f"""`✅` **User with ID `{user_id}` has been removed from the bot whitelist.**""",
        color=discord.Color(0x17004e)
    )

    if isinstance(ctx.author, discord.User):
        embed.set_thumbnail(url=ctx.author.avatar_url)
        embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
    elif isinstance(ctx.author, discord.Member):
        user = ctx.author
        avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
        embed.set_thumbnail(url=avatar_url)
        embed.set_footer(text=f"Requested by {user.name}")

    await ctx.send(embed=embed)

    
    

@bot.command(name='cmd')
async def command(ctx):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Commands Panel",
            description=f"""`❌` **You are not authorized to use this command.**
            Contact a staff member to be `whitelist`.""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)

        return

    embed = discord.Embed(
        title="Commands Panel",
        description=f"""
1. `ping` → **Displays bot latency.**
2. `dm <user_id> <message>` → **Send a private message to a member with the bot.**
3. `dmall <0/1/2/3> <all/on/off> <message>` → **Send a message to everyone on the server.**
4. `servers` → **Show the servers where the bot is.**
5. `get <server_id>` → **Get an invitation to a server where the bot is.**
6. `wl <user_id>` → **Whitelist an user.**
7. `unwl <user_id>` → **UnWhitelist an user.**""",
        color=discord.Color(0x17004e)
    )

    if isinstance(ctx.author, discord.User):
        embed.set_thumbnail(url=ctx.author.avatar_url)
        embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
    elif isinstance(ctx.author, discord.Member):
        user = ctx.author
        avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
        embed.set_thumbnail(url=avatar_url)
        embed.set_footer(text=f"Requested by {user.name}")

    await ctx.send(embed=embed)


    

@bot.command(name='ping')
async def ping(ctx):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Commands Panel",
            description=f"""`❌` **You are not authorized to use this command.**
            Contact a staff member to be `whitelist`.""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)

        return
    latency = round(bot.latency * 1000)  
    embed = discord.Embed(
        title="Bot Latency",
        description=f"""
`🤖` The bot's latency is
`{latency}ms`.""",
        color=discord.Color(0x17004e)
    )

    if isinstance(ctx.author, discord.User):
        embed.set_thumbnail(url=ctx.author.avatar_url)
        embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
    elif isinstance(ctx.author, discord.Member):
        user = ctx.author
        avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
        embed.set_thumbnail(url=avatar_url)
        embed.set_footer(text=f"Requested by {user.name}")

    await ctx.send(embed=embed)




@bot.command(name='dm')
async def send_dm(ctx, user_id: int, *, message):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Commands Panel",
            description=f"""`❌` **You are not authorized to use this command.**
            Contact a staff member to be `whitelist`.""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)

        return
    try:
      
        user = bot.get_user(user_id)
        if user:
        
            await user.send(message)
            embed = discord.Embed(
                title="DM Command",
                description=f"""`✅` Message sent successfully to `{user.name}`!
**Message** : *{message}* """,
                color=discord.Color(0x17004e)
            )
            if isinstance(ctx.author, discord.User):
                embed.set_thumbnail(url=ctx.author.avatar_url)
                embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
            elif isinstance(ctx.author, discord.Member):
                user = ctx.author
                avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
                embed.set_thumbnail(url=avatar_url)
                embed.set_footer(text=f"Requested by {user.name}")
            await ctx.send(embed=embed)
            print(Colorate.Horizontal(Colors.purple_to_blue, f"[+] Message sent to {user.name} | '{message}'"))
        else:     
            embed = discord.Embed(
                title="DM Command",
                description=f"""`❌` **Invalid user id...**
Try another id.""",
                color=discord.Color(0x17004e)
            )
            if isinstance(ctx.author, discord.User):
                embed.set_thumbnail(url=ctx.author.avatar_url)
                embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
            elif isinstance(ctx.author, discord.Member):
                user = ctx.author
                avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
                embed.set_thumbnail(url=avatar_url)
                embed.set_footer(text=f"Requested by {user.name}")
            await ctx.send(embed=embed)
    except discord.Forbidden:
            embed = discord.Embed(
                title="DM Command",
                description=f"""`❌` **Permission denied...**
Make sure you have activated intents.""",
                color=discord.Color(0x17004e)
            )
            if isinstance(ctx.author, discord.User):
                embed.set_thumbnail(url=ctx.author.avatar_url)
                embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
            elif isinstance(ctx.author, discord.Member):
                user = ctx.author
                avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
                embed.set_thumbnail(url=avatar_url)
                embed.set_footer(text=f"Requested by {user.name}")
            await ctx.send(embed=embed)
        

@bot.command(name='dmall')
async def send_dm_all(ctx, cooldown: int, target: str, *, message_content: str):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Commands Panel",
            description=f"""`❌` **You are not authorized to use this command.**
            Contact a staff member to be `whitelist`.""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)

        return
    if cooldown < 0 or cooldown > 3:
            embed = discord.Embed(
                title="DMall Command",
                description=f"""`❌` **The cooldown must be between `0` and `3`.**
Check the `cmd` commande for help.""",
                color=discord.Color(0x17004e)
            )
            if isinstance(ctx.author, discord.User):
                embed.set_thumbnail(url=ctx.author.avatar_url)
                embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
            elif isinstance(ctx.author, discord.Member):
                user = ctx.author
                avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
                embed.set_thumbnail(url=avatar_url)
                embed.set_footer(text=f"Requested by {user.name}")
            await ctx.send(embed=embed)

            return

    valid_targets = ['all', 'off', 'on']
    if target not in valid_targets:
            embed = discord.Embed(
                title="DMall Command",
                description=f"""`❌` **The target must be `all`, `off` or `on`.**
Check the `cmd` commande for help.""",
                color=discord.Color(0x17004e)
            )
            if isinstance(ctx.author, discord.User):
                embed.set_thumbnail(url=ctx.author.avatar_url)
                embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
            elif isinstance(ctx.author, discord.Member):
                user = ctx.author
                avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
                embed.set_thumbnail(url=avatar_url)
                embed.set_footer(text=f"Requested by {user.name}")
            await ctx.send(embed=embed)

            return

    success_count = 0
    failure_count = 0

    if target == 'all':
        members = ctx.guild.members
    elif target == 'off':
        members = [member for member in ctx.guild.members if member.status == discord.Status.offline and not member.bot]
    elif target == 'on':
        members = [member for member in ctx.guild.members if member.status in [discord.Status.online, discord.Status.dnd, discord.Status.idle] and not member.bot]

    for member in members:
        try:
            if not member.bot:
                await member.send(message_content)
                print(Colorate.Horizontal(Colors.purple_to_blue, f"[+] Message sent to {member.name} | '{message_content}'"))
                await asyncio.sleep(cooldown)
                success_count += 1
        except discord.Forbidden:
            print(Colorate.Horizontal(Colors.purple_to_blue, f"[-] Unable to send a message to {member.name}"))
            failure_count += 1

    embed = discord.Embed(
                title="DMall Command",
                description=f"""`✅` **DMall finished !**
I successfuly sended a message to `{success_count} users`.
I got `{failure_count} failure`.""",
                color=discord.Color(0x17004e)
            )
    if isinstance(ctx.author, discord.User):
                embed.set_thumbnail(url=ctx.author.avatar_url)
                embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
    elif isinstance(ctx.author, discord.Member):
                user = ctx.author
                avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
                embed.set_thumbnail(url=avatar_url)
                embed.set_footer(text=f"Requested by {user.name}")
    await ctx.send(embed=embed)
    print(Colorate.Horizontal(Colors.purple_to_blue, f"[+] Successfuly sended {success_count} messages !"))
    print(Colorate.Horizontal(Colors.purple_to_blue, f"[-] Got {failure_count} failure"))


@bot.command(name='servers')
async def show_servers(ctx):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Commands Panel",
            description=f"""`❌` **You are not authorized to use this command.**
            Contact a staff member to be `whitelist`.""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)

        return
    guilds_info = []

    for guild in bot.guilds:
        members_count = len(guild.members)
        guild_info = {
            'name': guild.name,
            'id': guild.id,
            'members_count': members_count
        }
        guilds_info.append(guild_info)

    guilds_info.sort(key=lambda x: x['members_count'], reverse=True)

    embed = discord.Embed(
        title="Servers List",
        description="Here is the list of servers where I am present:",
        color=discord.Color(0x17004e)
    )

    for info in guilds_info:
        embed.add_field(
            name=f"- {info['name']} (ID: {info['id']})",
            value=f" - Members: {info['members_count']}",
            inline=False
        )

    if isinstance(ctx.author, discord.User):
        embed.set_thumbnail(url=ctx.author.avatar_url)
        embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
    elif isinstance(ctx.author, discord.Member):
        user = ctx.author
        avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
        embed.set_thumbnail(url=avatar_url)
        embed.set_footer(text=f"Requested by {user.name}")

    await ctx.send(embed=embed)

@bot.command(name='get')
async def get_server_invite(ctx, server_id: int):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Commands Panel",
            description=f"""`❌` **You are not authorized to use this command.**
            Contact a staff member to be `whitelist`.""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)
        return

    server = bot.get_guild(server_id)

    if server is None:
        embed = discord.Embed(
            title="Server Invite Manager",
            description=f"""`❌` **Server with ID `{server_id}` not found.**""",
            color=discord.Color(0x17004e)
        )

        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)
        return

    invite = await server.text_channels[0].create_invite(max_uses=1, unique=True)

    embed = discord.Embed(
        title="Server Invite Manager",
        description=f"""`✅` **Here is the invitation to the server with ID `{server_id}`:**
{invite.url}""",
        color=discord.Color(0x17004e)
    )

    if isinstance(ctx.author, discord.User):
        embed.set_thumbnail(url=ctx.author.avatar_url)
        embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
    elif isinstance(ctx.author, discord.Member):
        user = ctx.author
        avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
        embed.set_thumbnail(url=avatar_url)
        embed.set_footer(text=f"Requested by {user.name}")

    await ctx.send(embed=embed)

@bot.command(name='userinfo')
async def userinfo(ctx, member: discord.Member = None):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Commands Panel",
            description="`❌` **You are not authorized to use this command.**\nContact a staff member to be `whitelist`.",
            color=discord.Color(0x17004e)
        )
        avatar_url = ctx.author.avatar.url if hasattr(ctx.author, 'avatar') and ctx.author.avatar else ctx.author.default_avatar.url
        embed.set_thumbnail(url=avatar_url)
        embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=avatar_url)
        await ctx.send(embed=embed)
        return

    member = member or ctx.author
    avatar_url = member.avatar.url if member.avatar else member.default_avatar.url

    embed = discord.Embed(
        title=f"User Info - {member.name}",
        color=discord.Color(0x17004e)
    )
    embed.set_thumbnail(url=avatar_url)
    embed.add_field(name="🆔 ID", value=member.id, inline=True)
    embed.add_field(name="📅 Account Created", value=member.created_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name="📥 Joined Server", value=member.joined_at.strftime("%d/%m/%Y"), inline=True)
    embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar.url if ctx.author.avatar else ctx.author.default_avatar.url)

    await ctx.send(embed=embed)

from deep_translator import GoogleTranslator

@bot.command(name='translate')
async def translate_cmd(ctx, lang: str, *, text: str):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    # Vérif whitelist
    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Commands Panel",
            description=f"""`❌` **You are not authorized to use this command.**

Contact a staff member to be `whitelist`.""",
            color=discord.Color(0x17004e)
        )
        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")
        await ctx.send(embed=embed)
        return

    try:
        translated = GoogleTranslator(source='auto', target=lang).translate(text)
    except Exception as e:
        await ctx.send(f"❌ Erreur lors de la traduction : {e}")
        return

    embed = discord.Embed(
        title="Translation Result",
        description=f"**Original:** {text}\n**Translated ({lang}):** {translated}",
        color=discord.Color(0x17004e)
    )
    if isinstance(ctx.author, discord.User):
        embed.set_thumbnail(url=ctx.author.avatar_url)
        embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
    elif isinstance(ctx.author, discord.Member):
        user = ctx.author
        avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
        embed.set_thumbnail(url=avatar_url)
        embed.set_footer(text=f"Requested by {user.name}")

    await ctx.send(embed=embed)

import aiohttp

@bot.command(name='weather')
async def weather_cmd(ctx, *, city: str):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Commands Panel",
            description=f"""`❌` **You are not authorized to use this command.**

Contact a staff member to be `whitelist`.""",
            color=discord.Color(0x17004e)
        )
        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Requested by {user.name}")

        await ctx.send(embed=embed)
        return

    api_key = "1104e3b0c458a73c63e957dd95b442c5"  # ta clé API OpenWeatherMap

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=fr"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                await ctx.send("❌ Ville introuvable ou erreur API.")
                return
            data = await resp.json()

    weather_desc = data["weather"][0]["description"].capitalize()
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]

    embed = discord.Embed(
        title=f"Météo pour {city.capitalize()}",
        description=f"{weather_desc}\n🌡 Température: {temp}°C\n💧 Humidité: {humidity}%\n🌬 Vent: {wind_speed} m/s",
        color=discord.Color(0x17004e)
    )

    if isinstance(ctx.author, discord.User):
        embed.set_thumbnail(url=ctx.author.avatar_url)
        embed.set_footer(text=f"Requested by {ctx.author.name}", icon_url=ctx.author.avatar_url)
    elif isinstance(ctx.author, discord.Member):
        user = ctx.author
        avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
        embed.set_thumbnail(url=avatar_url)
        embed.set_footer(text=f"Requested by {user.name}")

    await ctx.send(embed=embed)

# Assure-toi d’avoir ceci juste après la création du bot pour éviter les conflits avec la commande help intégrée
bot.remove_command('help')

@bot.command(name='help')
async def help_cmd(ctx):
    with open('wl.txt', 'r') as file:
        whitelist = [line.strip() for line in file]

    if str(ctx.author.id) not in whitelist:
        embed = discord.Embed(
            title="Panel de commandes",
            description="""`❌` **Vous n'êtes pas autorisé à utiliser cette commande.**

Contactez un membre du staff pour être `whitelist`.""",
            color=discord.Color(0x17004e)
        )
        if isinstance(ctx.author, discord.User):
            embed.set_thumbnail(url=ctx.author.avatar_url)
            embed.set_footer(text=f"Demandé par {ctx.author.name}", icon_url=ctx.author.avatar_url)
        elif isinstance(ctx.author, discord.Member):
            user = ctx.author
            avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
            embed.set_thumbnail(url=avatar_url)
            embed.set_footer(text=f"Demandé par {user.name}")

        await ctx.send(embed=embed)
        return

    embed = discord.Embed(
        title="📖 Liste des commandes disponibles",
        color=discord.Color(0x17004e),
        description="""
**!ping**  
*Exemple :* `!ping`  
Affiche la latence actuelle du bot (temps de réponse).

**!dm**  
*Exemple :* `!dm <id de l'utilisateur> <message>`  
Envoie un message privé (DM) à un membre du serveur via le bot.  
Par exemple : `!dm 123456789012345678 Bonjour !`

**!dmall**  
*Exemple :* `!dmall <cooldown en secondes> <all/on/off> <message>`  
Envoie un message privé à plusieurs membres du serveur.  
- `cooldown` : délai entre chaque message (ex : 1)  
- `all` : tous les membres  
- `on` : membres en ligne uniquement  
- `off` : membres hors ligne uniquement  
Exemple : `!dmall 2 on Salut à tous les connectés !`

**!servers**  
*Exemple :* `!servers`  
Affiche la liste des serveurs où le bot est présent.

**!get**  
*Exemple :* `!get <id du serveur>`  
Donne une invitation temporaire vers un serveur où le bot est présent.  
Par exemple : `!get 987654321098765432`

**!wl**  
*Exemple :* `!wl <id de l'utilisateur>`  
Ajoute un utilisateur à la whitelist pour lui permettre d'utiliser les commandes restreintes.  
Exemple : `!wl 123456789012345678`

**!unwl**  
*Exemple :* `!unwl <id de l'utilisateur>`  
Retire un utilisateur de la whitelist.  
Exemple : `!unwl 123456789012345678`

**!weather**  
*Exemple :* `!weather <nom de la ville>`  
Affiche la météo actuelle pour une ville donnée.  
Exemple : `!weather Paris`

**!translate**  
*Exemple :* `!translate <code langue cible> <texte à traduire>`  
Traduit un texte vers la langue spécifiée avec le code ISO 2 lettres (ex : fr, en, es).  
Exemple : `!translate fr Hello, how are you?`

"""
    )

    if isinstance(ctx.author, discord.User):
        embed.set_thumbnail(url=ctx.author.avatar_url)
        embed.set_footer(text=f"Demandé par {ctx.author.name}", icon_url=ctx.author.avatar_url)
    elif isinstance(ctx.author, discord.Member):
        user = ctx.author
        avatar_url = user.avatar.url if user.avatar else user.default_avatar.url
        embed.set_thumbnail(url=avatar_url)
        embed.set_footer(text=f"Demandé par {user.name}")

    await ctx.send(embed=embed)

bot.run(bot_token) 
