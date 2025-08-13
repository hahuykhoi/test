import discord
from discord.ext import commands,tasks
import os
from time import sleep
import discord.utils
import functools
from discord.ext.tasks import loop
from dotenv import *
import asyncio
from discord import app_commands
from datetime import datetime
import random
import yt_dlp
import requests
import youtube_dl
import DENO_DW
import VIDEO_SERVER
import datetime as dtime
from discord.ui import Button, View
from collections import deque
from discord.gateway import DiscordWebSocket
import logging
import urllib.parse
from discord import FFmpegPCMAudio, PCMVolumeTransformer
import val
from collections import defaultdict, deque
DENO_DW.dns_google()
load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')
allowed_mentions = discord.AllowedMentions(everyone = True)
intents = discord.Intents.default()
intents.typing = False
intents.presences = False
intents.members = True 
intents.guilds = True
intents.voice_states = True
intents.messages = True
intents.message_content = True
intents.guild_messages = True
intents.message_content = True 
play_start_time = 0  
queue = deque()
client  = commands.Bot(command_prefix="/",intents=intents,reconnect=True)
# handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
# DiscordWebSocket.DEFAULT_TIMEOUT = 60.0
@commands.has_permissions(kick_members = True)
@commands.has_permissions(ban_members = True)
@client.event
async def on_ready():
    print(f"{client.user} đã kết nối với máy chủ ! ")
    if client.ws is not None:
        client.ws._heartbeat_timeout = 120
    send_new_year_message.start()
    try:
        synced = await client.tree.sync()
    except Exception as e:
        print(e)
@client.tree.command(name="hello" ,description="xin chào mọi người !")
async def hello(interaction : discord.Interaction):
    await interaction.response.send_message(f"Xin chào {interaction.user.mention} Tôi Là Bot_Test Được Lập Trình Bởi *DENO9099* Và đang được sử dụng bởi tiendat")
    button1 = Button(label=f"Cái tên của bạn do ai đặt ?", style=discord.ButtonStyle.primary)
    button2 = Button(label=f"Tại sao bạn có thể hoạt động 24/24?", style=discord.ButtonStyle.primary)
    button3 = Button(label=f"Tại sao tích hợp AI Gemini chứ không phải ChatGPT hay AI khác ?", style=discord.ButtonStyle.primary)
    button4 = Button(label=f"Mục dích tạo ra bạn là gì ?", style=discord.ButtonStyle.primary)
    async def button_callback(interaction: discord.Interaction):
        await interaction.response.send_message(f"Xin chào, {interaction.user.mention} - Cảm ơn đã đặt câu hỏi về cái tên {client.user.mention} thì được **ADMIN : tiendat** đặt cho và tôi nghĩ đó cũng là cái tên tốt cho tôi.", ephemeral=True)
    async def button_callback2(interaction: discord.Interaction):
        await interaction.response.send_message(f"Xin chào, {interaction.user.mention} - Cảm ơn đã đặt câu hỏi về vấn đề này vì source code của bot đang được chạy trên mãy cũ của admin 😊 ", ephemeral=True)
    async def button_callback3(interaction: discord.Interaction):
        await interaction.response.send_message(f"Xin chào, {interaction.user.mention} - Cảm ơn đã đặt câu hỏi về vấn đề này vì **ChatGPT** API có giá khá cao với ADMIN không thể chi trả được(nghèo), nhưng sau này Bot sẽ được tích hợp thêm nhiều AI chất lượng khác 😄", ephemeral=True)
    async def button_callback4(interaction: discord.Interaction):
        await interaction.response.send_message(f"Xin chào, {interaction.user.mention} - Cảm ơn đã đặt câu hỏi về vấn đề này mục đích tại ra {client.user.mention} để quản lý server discord của bạn và giúp bạn giải trí trên discord !  ", ephemeral=True)
    button1.callback = button_callback
    button2.callback = button_callback2
    button3.callback = button_callback3
    button4.callback = button_callback4
    view = View()
    view.add_item(button1)
    view.add_item(button2)
    view.add_item(button3)
    view.add_item(button4)
    await interaction.followup.send(f"Sau đây là một số câu hỏi cho các bạn thắc mắc về **{client.user.mention}** xin lỗi vì sự bất tiện này vì **{client.user.mention}** chỉ là bot chứ không phải AI nếu bạn muốn dùng AI thì bạn có thể dùng */gemini* để hỏi gemini của google nha : ",view=view)
@client.tree.command(name="kick" ,description="Đạp ai đó ra khỏi server ! ")
async def kick(interaction : discord.Interaction, member : discord.Member, *,reason : str = ""):
    if not interaction.user.guild_permissions.kick_members:
        await interaction.response.send_message("Không có thằng bố nào để đá")
        return
    try :
        await member.kick(reason=reason)
        if reason == "":
            await interaction.response.send_message(f"Thằng Bố Láo {member.mention} đã bị đá với lý do *Thích thì đá*")
        else:
            await interaction.response.send_message(f"Thằng Bố Láo {member.mention} đã bị đá với lý do *{reason}*")
    except discord.Forbidden:
        await interaction.response.send_message(f"Thằng này chức cao quá không đá được ! ")
    except discord.HTTPException as e:
        await interaction.response.send_message(f"An error occurred: {e}")   
@client.tree.command(name="ban" ,description="cấm ai đó ra khỏi server ! ")
async def ban(interaction : discord.Interaction,member : discord.Member, *,reason : str = ""):
    if not interaction.user.guild_permissions.kick_members:
        await interaction.response.send_message("Không có thằng bố nào để ban")
        return
    try :
        await member.ban(reason=reason)
        if reason == "":
            await interaction.response.send_message(f"Thằng Bố Láo {member.mention} đã bị cấm với lý do *bố mày thích*")
        else:
            await interaction.response.send_message(f"Thằng Bố Láo {member.mention} đã bị cấm với lý do *{reason}*")
    except discord.Forbidden:
        await interaction.response.send_message(f"Thằng này chức cao quá không ban được ! (Bot chỉ có thể ban nhưng người dưới quền bot)")
    except discord.HTTPException as e:
        await interaction.response.send_message(f"An error occurred: {e}")
@client.tree.command(name="unban" ,description="Huỷ cấm ai đó ra khỏi server ! ")
async def unban(interaction : discord.Interaction,user : discord.User,):
    try:
        await interaction.guild.unban(user)  # Unban the user
        await interaction.response.send_message(f"Đã Huỷ Lệnh Cấm Với *{user.name}* !")
    except discord.NotFound:
        await interaction.response.send_message(f"*{user.name}* Không bị cấm ! ")
    except discord.Forbidden:
        await interaction.response.send_message("Không đủ quyền hạn Huỷ lệnh cấm ! ")
    except discord.HTTPException as e:
        await interaction.response.send_message(f"An error occurred while unbanning {user.name}: {e}")    
async def role_autocomplete(interaction: discord.Interaction, current: str):
    roles = interaction.guild.roles
    filtered = [
        app_commands.Choice(name=role.name, value=str(role.id))
        for role in roles
        if current.lower() in role.name.lower()
        and not role.managed
        and role.name != "@everyone"
    ]
    return filtered[:25]

@client.tree.command(name="setrole", description="Thêm vai trò cho ai trong server!")
@app_commands.describe(member="Người nhận role", role_name="Vai trò cần gán")
async def setrole(interaction: discord.Interaction, member: discord.Member, role_name: str):
    role = interaction.guild.get_role(int(role_name))
    if role:
        await member.add_roles(role)
        await interaction.response.send_message(f"✅ Đã thêm vai trò **{role.name}** cho **{member.display_name}**!")
    else:
        await interaction.response.send_message("❌ Không tìm thấy vai trò!")

setrole.autocomplete("role_name")(role_autocomplete)
COLOR_CHOICES = [
    app_commands.Choice(name="Red", value="red"),
    app_commands.Choice(name="Green", value="green"),
    app_commands.Choice(name="Blue", value="blue"),
    app_commands.Choice(name="Yellow", value="yellow"),
    app_commands.Choice(name="Purple", value="purple"),
    app_commands.Choice(name="Orange", value="orange"),
    app_commands.Choice(name="Pink", value="pink"),
    app_commands.Choice(name="White", value="white"),
    app_commands.Choice(name="Black", value="black"),
    app_commands.Choice(name="Gray", value="gray"),
]
@client.tree.command(name="create_role", description="Tạo vai trò trong server!")
@app_commands.describe(role_name="Tên vai trò", color="Màu vai trò")
@app_commands.choices(color=COLOR_CHOICES)
async def create_role(interaction : discord.Interaction,role_name : str,color : str):
    def texttohex():
        return {
            "red": "#ff0000",
            "green": "#00ff00",
            "blue": "#0000ff",
            "yellow": "#ffff00",
            "purple": "#800080",
            "orange": "#ffa500",
            "pink": "#ffc0cb",
            "white": "#ffffff",
            "black": "#000000",
            "gray": "#808080",
        }
    try:
        color_hex = texttohex().get(color.lower(), color)
        if not color_hex.startswith("#"):
            color_hex = f"#{color_hex}"
        role_color = discord.Colour(int(color_hex.lstrip("#"), 16))
        role = await interaction.guild.create_role(name=role_name,color=role_color,reason=f"Tạo role theo yêu cầu của người dùng {interaction.user.mention}")
        await interaction.response.send_message(f"role ***{role_name}*** được tạo thành công ! ")
    except discord.Forbidden:
        await interaction.response.send_message('Bot không có quyền tạo role ! (hãy cấp quền tạo vai trò cho Bot trước khi dùng lệnh)')
    except discord.HTTPException as e:
        await interaction.response.send_message(f'Có lỗi khi tạo role: {e}')
@client.event
async def on_message(message):
    if message.author.bot:
        return
    elif 'bot' in message.content.lower():
        await message.channel.send(f'Hello , Mình Là Bot Của Server Này Có Việc Cứ Gọi Mình Nha ! ')
    elif 'command' in message.content.lower():
        await message.channel.send(f'Để sử dụng lệnh hãy dùng prefix / vào thanh tin nhắn ! ')
    elif client.user.name in message.content.lower():
        await message.channel.send(f'Xin chào tìm mình có việc gì vậy ạ ! ')
    elif "what's new" in message.content.lower():
        await message.channel.send(f'- Bạn quá pro với valorant hãy sử dụng đoán rank của {client.user.mention} sử dung câu lệnh /guess_rank')
@client.tree.command(name="con_so_may_man" ,description="random ra 1 số ngẫu nhiên")
async def con_so_may_man(interaction : discord.Interaction,min : int ,max : int):
    if min>max:
        await interaction.response.send_message(f"Không hợp Lệ ! ")
    await interaction.response.send_message(f"con số may mắn là ***{random.randint(min,max)}***")
@client.tree.command(name = 'join_voice_chat',description='Vào voice chat')
async def join_voice_chat(interaction : discord.Interaction):
    if interaction.user.voice:
        channel = interaction.user.voice.channel
        await channel.connect()
        await interaction.response.send_message(f"đã Tham gia vào ***{channel.name}*** !")
    else:
        await interaction.response.send_message("Bạn cần vào kênh voice trước ! ")
@client.tree.command(name = 'leave_voice_chat',description='Thoát voice chat')
async def leave_voice_chat(interaction : discord.Interaction):
    if interaction.guild.voice_client:
        await interaction.guild.voice_client.disconnect()
        await interaction.response.send_message("Đã Thoát Khỏi Voice chat")
    else:
        await interaction.response.send_message("Tôi Không ở Trong voice chat !")
voice_clients = {}
track_queues = defaultdict(deque)
stop_playbacks = {}

ydl_opts = {
    'format': 'bestaudio',
    'quiet': True,
    'nocheckcertificate': True,
    'noplaylist': False,
    'geo_bypass': True,
    'playlist_items': '1',
    'ignoreerrors': True
}

ffmpeg_options = {
    'before_options': '-nostdin -reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn'
}
async def fetch_stream(url):
    loop = asyncio.get_event_loop()

    def _get_info():
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            try:
                info = ydl.extract_info(url, download=False, process=True)
                if 'entries' in info:
                    info = info['entries'][0]
                return info
            except Exception as e:
                print(f"[LỖI yt_dlp] {e}")
                # Debug: List available formats
                info = ydl.extract_info(url, download=False, process=False)
                formats = info.get('formats', [])
                print(f"[DEBUG] Available formats: {[f['format_id'] for f in formats]}")
                raise

    try:
        info = await loop.run_in_executor(None, _get_info)

        if not info or not isinstance(info, dict):
            raise Exception("Không thể lấy được thông tin video từ yt_dlp.")

        stream_url = info.get('url') or info.get('webpage_url')

        if not stream_url:
            raise Exception("Không tìm thấy stream URL.")

        return stream_url, info.get('title', 'Unknown'), info.get('duration', 0)

    except Exception as e:
        print(f"[LỖI yt_dlp] {e}")
        raise Exception("Không thể lấy được stream từ yt_dlp.")

async def play_next(guild_id):
    if not track_queues[guild_id]:
        voice = voice_clients.get(guild_id)
        if voice and voice.is_connected():
            await voice.disconnect()
        voice_clients.pop(guild_id, None)
        return

    url, requester = track_queues[guild_id].popleft()
    voice = voice_clients[guild_id]
    stop_playbacks[guild_id] = False

    progress_msg = None  # Gán mặc định để tránh lỗi UnboundLocalError

    try:
        stream_url, title, duration = await fetch_stream(url)

        source = discord.FFmpegPCMAudio(stream_url, **ffmpeg_options)
        source = discord.PCMVolumeTransformer(source, volume=0.25)

        def after_play(_):
            fut = play_next(guild_id)
            asyncio.run_coroutine_threadsafe(fut, client.loop)

        voice.play(source, after=after_play)

        channel = requester.guild.system_channel or requester.channel
        progress_msg = await channel.send(f"🎶 Đang phát: **{title}**")

        # Nút điều khiển
        view = View(timeout=None)
        btn_pause = Button(style=discord.ButtonStyle.primary, emoji="⏸")
        btn_resume = Button(style=discord.ButtonStyle.success, emoji="▶️")
        btn_stop = Button(style=discord.ButtonStyle.danger, emoji="⏹")

        async def guard(interaction):
            if interaction.user != requester and not interaction.user.guild_permissions.manage_channels:
                await interaction.response.send_message("Bạn không có quyền điều khiển.", ephemeral=True)
                return False
            return True

        async def pause_cb(interaction):
            if not await guard(interaction): return
            if voice.is_playing(): voice.pause()
            await interaction.response.defer()

        async def resume_cb(interaction):
            if not await guard(interaction): return
            if voice.is_paused(): voice.resume()
            await interaction.response.defer()

        async def stop_cb(interaction):
            if not await guard(interaction): return
            stop_playbacks[guild_id] = True
            voice.stop()
            await interaction.response.send_message("⏹ Đã dừng phát nhạc.", ephemeral=True)
            try:
                await progress_msg.delete()
            except discord.NotFound:
                pass

        btn_pause.callback = pause_cb
        btn_resume.callback = resume_cb
        btn_stop.callback = stop_cb
        view.add_item(btn_pause)
        view.add_item(btn_resume)
        view.add_item(btn_stop)

        await progress_msg.edit(content=f"🎶 Đang phát: **{title}**", view=view)

        start_time = asyncio.get_event_loop().time()
        paused_time = 0

        while voice.is_playing() or voice.is_paused():
            if stop_playbacks[guild_id]:
                break
            if voice.is_paused():
                pause_start = asyncio.get_event_loop().time()
                while voice.is_paused():
                    await asyncio.sleep(0.5)
                paused_time += asyncio.get_event_loop().time() - pause_start
            elapsed = asyncio.get_event_loop().time() - start_time - paused_time
            current = min(int(elapsed), duration)
            filled = int((current / duration) * 20) if duration > 0 else 20
            bar = f"[{'█' * filled}{'░' * (20 - filled)}]"
            left = duration - current
            try:
                await progress_msg.edit(content=f"🎶 **{title}**\n{bar} {str(dtime.timedelta(seconds=left))} còn lại", view=view)
            except discord.NotFound:
                break
            await asyncio.sleep(1)

        try:
            await progress_msg.edit(content=f"✅ **{title}** đã phát xong!", view=None)
            await asyncio.sleep(1)
            await progress_msg.delete()
        except discord.NotFound:
            pass

    except Exception as e:
        print(f"Lỗi phát: {e}")
        if progress_msg:
            try:
                await progress_msg.edit(content="❌ Lỗi phát nhạc!", view=None)
            except discord.NotFound:
                pass
        else:
            channel = requester.guild.system_channel or requester.channel
            await channel.send(f"❌ Lỗi phát nhạc: `{e}`")


@client.tree.command(name="play_yt_music", description="Phát nhạc từ YouTube")
async def play_yt_music(interaction: discord.Interaction, url: str):
    await interaction.response.defer()

    if interaction.guild is None:
        await interaction.followup.send("⚠ Lệnh này chỉ dùng trong server.")
        return

    user_voice = interaction.user.voice.channel if interaction.user.voice else None
    if not user_voice or interaction.user.voice.channel.guild.id != interaction.guild.id:
        await interaction.followup.send("⚠ Bạn cần vào kênh voice của server này trước.")
        return

    voice = interaction.guild.voice_client
    if not voice:
        voice = await user_voice.connect()
        voice_clients[interaction.guild.id] = voice
    elif voice.channel != user_voice:
        await voice.move_to(user_voice)

    track_queues[interaction.guild.id].append((url, interaction.user))
    await interaction.followup.send("✅ Đã thêm vào hàng đợi!")

    if not voice.is_playing() and not voice.is_paused():
        await play_next(interaction.guild.id)
@client.tree.command(name='gemini', description="Hỏi AI gemini ! ")
async def gemini(interaction : discord.Interaction,message : str):
    await interaction.response.send_message('Đang tải dữ liệu ! ')
    lt = []
    headers = {
    'Content-Type': 'application/json',
    }

    params = {
        'key': os.getenv('gemini_api_key'),
    }

    json_data = {
        'contents': [
            {
                'parts': [
                    {
                        'text': message,
                    },
                ],
            },
        ],
    }
    try:
        lengh = []
        response = requests.post(
        'https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent',
        params=params,
        headers=headers,
        json=json_data,
            ).json()
        b= response['candidates'][0]['content']['parts'][0]['text']
        a = len(b)
        lengh.append(a)
        while a>1992:
            a = a-1992
            lengh.append(a)
        lengh.append(0)
        lengh.sort()
        paginator = commands.Paginator()
        for i in range(round(len(lengh)/2)):
            paginator.add_line(b[lengh[i]:lengh[i+1]],)
        
        for page in paginator.pages:
            await interaction.followup.send(page)
    except Exception as e:
        print(e)


async def before_daily_message():
    await client.wait_until_ready()  
@client.event
async def on_member_join(member):
    await welcome_member(member)

async def welcome_member(member: discord.Member):
    channel = member.guild.system_channel
    if not channel:
        channel = next((c for c in member.guild.text_channels if c.permissions_for(member.guild.me).send_messages), None)

    if channel:
        try:
            await channel.send(
            f"Xin chào, chào mừng đến sever {member.mention}! 🎉\n"
            "Nếu bạn cần tool có thể vào #Share-Tool\n"
            "Còn nếu bạn có vấn đề gì xin hãy vào #Góc-Hỏi-Thắc-Mắc"
)

            print(f"Đã gửi tin nhắn chào mừng đến {member.name}")
        except Exception as e:
            print(f"Lỗi khi gửi tin nhắn chào mừng: {e}")
    else:
        print("Không tìm thấy kênh nào bot có thể gửi tin nhắn.")
@client.tree.command(name='random_dog_img',description='Tạo ảnh ngẫu nhiên của loài chó :)) ! ')
async def random_dog_img(interaction : discord.Interaction):
    s = requests.get('https://dog.ceo/api/breeds/image/random')
    if s.status_code == 200:
        await interaction.response.send_message(s.json()['message'])
    else:
        await interaction.response.send_message(f'Đã xảy ra lỗi api mã lỗi : *{s.status_code}*')
@tasks.loop(minutes=1) 
async def send_new_year_message():
    now = datetime.now().strftime("%H:%M")
    dt = datetime.now().strftime("%d/%m/%Y")
    if now == '00:00' and dt=='29/01/2025':
        for guild in client.guilds:
            for channel in guild.text_channels:  
                try:
                    if channel.permissions_for(guild.me).send_messages:
                        await channel.send("https://tenor.com/view/2025-2025-new-year-2025-new-years-2025-fireworks-new-years-eve-gif-17589952642808242754")
                        await channel.send(f"`**Chúc mừng năm mới!** {client.user.name} Mong rằng mọi giấc mơ của bạn sẽ trở thành hiện thực, mọi khó khăn đều tan biến, và bạn sẽ gặt hái được những thành công to lớn trong năm **2025**. {client.user.name} xin cảm ơn các bạn đã đồng hành với {client.user.name} trong năm qua , mặc dù bẫn trong thời gian bot trong giai đoạn **BETA** {client.user.name} sẽ hứa hẹn thật nhiều update thú vị trong năm sau. Xin cảm ơn ! `")
                        break 
                    else:
                        await channel.send("Không có quyền gửi tin nhắn !")
                        break
                except Exception as e:
                    print(f"Gửi tin nhắn thất bại channel {channel.name} guild {guild.name}: {e}")
ANIME_DIR = '/root/gdrive'
BASE_URL = 'http://103.211.201.87:8080/files'
# class MyClient(discord.Client):
#     def __init__(self):
#         super().__init__(intents=discord.Intents.default())
#         self.tree = app_commands.CommandTree(self)

#     async def setup_hook(self):
#         await self.tree.sync()



# Gợi ý tên anime



LIST_GAME = ['valorant']
async def name_game_autocomplete(
    interaction: discord.Interaction,
    current: str
) -> list[app_commands.Choice[str]]:
    """Gợi ý tên game khi người dùng gõ."""
    return [
        app_commands.Choice(name=game, value=game)
        for game in LIST_GAME
        if current.lower() in game.lower()
    ]

@client.tree.command(name='guess_rank', description='Đoán rank game')
@app_commands.autocomplete(name_game=name_game_autocomplete)
async def guess_rank(interaction: discord.Interaction, name_game: str):
    """Lấy video đoán rank nếu game được tìm thấy, nếu không thì thông báo lỗi."""
    await interaction.response.defer()
    if name_game not in LIST_GAME:
        await interaction.followup.send(
            f"❌ Tên game **{name_game}** không tìm thấy! Vui lòng kiểm lại chính tả hoặc lựa chọn từ gợi ý.")
        return
    
    # Nếu tìm được game, tiếp tục xử lý
    data = random.choice(val.guessrank()) 
    video = "https://youtu.be/" + data['url'] + "/"
    await interaction.followup.send(video)
    await interaction.followup.send("-> Rank Của Video Trên Là : " + "||" + data['rank'] + "||")
@client.event
async def on_guild_join(guild):
    """Sự kiện khi bot được thêm vào một server."""
    channel = guild.system_channel
    if channel:
        await channel.send(
            "🎉 Bot vừa được thêm vào server!\n\n"
            "Dưới đây là một số hướng dẫn cơ bản để bạn bắt đầu:\n"
            "➥ Dùng `/hello` để xem thông tin bot.\n"
            "➥ Dùng `/your-command` để thực hiện một lệnh cụ thể.\n"
            "➥ Nếu bạn cần trợ giúp thêm, hãy liên hệ với huykhoiha.11\n\n"
            "Cảm ơn bạn đã mời bot vào server! ❤️"
        )
client.run(TOKEN)
