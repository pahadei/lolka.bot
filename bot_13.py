import lolka
from lolka import app_commands, ui
from lolka.ext import commands, tasks
from datetime import timedelta, datetime
import asyncio
import json
import os
import random
import html
import io

# ==================== НАСТРОЙКИ ====================
TOKEN = "MTAwMDQwNTk3OTAyMzM2MQ.ssc7ahTXEivNE0EIy_fJ-oaINF_u5cdsAK-s9EzD8jU"
ALLOWED_ROLE_NAMES = ["Администратор", "Модератор Сервера"]
SUPPORT_ROLE_NAMES = ["Администратор", "Модератор Сервера"]
TICKET_CATEGORY_NAME = "Тикеты"
APPLICATION_CHANNEL_NAME = "заявки"
ROLE_APPLICATION_CHANNEL_NAME = "заявки-на-роль"
REPORT_CHANNEL_NAME = "репорты"
LOG_CHANNEL_NAME = "логи"
VOICE_LOG_CHANNEL_NAME = "логи-голос"
VERIFY_CHANNEL_NAME = "верификация"
VERIFY_ROLE_NAME = "Неверифицирован"
MEMBER_ROLE_NAME = "Участник"
ACHIEVEMENT_CHANNEL_NAME = "достижения"
WARN_FILE = "warns.json"
TEMP_FILE = "temp_punishments.json"
STATS_FILE = "mod_stats.json"
LEVELS_FILE = "levels.json"
ROLES_FILE = "self_roles.json"
CONFIG_FILE = "config.json"
EVENTS_FILE = "events.json"
BLACKLIST_FILE = "blacklist.json"
ECONOMY_FILE = "economy.json"
ACHIEVEMENTS_FILE = "achievements.json"
TEMPLATES_FILE = "templates.json"
DAILY_STATS_FILE = "daily_stats.json"

# ==================== ИНТЕНТЫ ====================
intents = lolka.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True

# ==================== ВОПРОСЫ ДЛЯ ВЕРИФИКАЦИИ (100 штук) ====================
VERIFY_QUESTIONS = [
    ("Сколько будет 3 + 5?", "8"), ("Сколько будет 10 - 4?", "6"), ("Сколько будет 7 + 2?", "9"),
    ("Сколько будет 12 / 3?", "4"), ("Сколько будет 6 * 2?", "12"), ("Сколько будет 9 + 1?", "10"),
    ("Сколько будет 15 - 7?", "8"), ("Сколько будет 4 * 4?", "16"), ("Сколько будет 20 / 5?", "4"),
    ("Сколько будет 11 + 3?", "14"), ("Сколько будет 18 - 9?", "9"), ("Сколько будет 5 * 3?", "15"),
    ("Сколько будет 14 / 2?", "7"), ("Сколько будет 8 + 6?", "14"), ("Сколько будет 17 - 5?", "12"),
    ("Сколько будет 2 * 7?", "14"), ("Сколько будет 24 / 4?", "6"), ("Сколько будет 13 + 4?", "17"),
    ("Сколько будет 19 - 3?", "16"), ("Сколько будет 6 * 6?", "36"), ("Сколько будет 30 / 5?", "6"),
    ("Сколько будет 21 + 9?", "30"), ("Сколько будет 25 - 8?", "17"), ("Сколько будет 3 * 9?", "27"),
    ("Сколько будет 16 / 4?", "4"), ("Сколько будет 7 + 8?", "15"), ("Сколько будет 22 - 6?", "16"),
    ("Сколько будет 5 * 5?", "25"), ("Сколько будет 36 / 6?", "6"), ("Сколько будет 14 + 7?", "21"),
    ("Сколько будет 28 - 9?", "19"), ("Сколько будет 4 * 8?", "32"), ("Сколько будет 45 / 9?", "5"),
    ("Сколько будет 11 + 9?", "20"), ("Сколько будет 33 - 14?", "19"), ("Сколько будет 7 * 7?", "49"),
    ("Сколько будет 56 / 8?", "7"), ("Сколько будет 15 + 15?", "30"), ("Сколько будет 40 - 12?", "28"),
    ("Сколько будет 9 * 4?", "36"), ("Сколько будет 63 / 7?", "9"), ("Сколько будет 23 + 8?", "31"),
    ("Сколько будет 50 - 17?", "33"), ("Сколько будет 6 * 8?", "48"), ("Сколько будет 72 / 9?", "8"),
    ("Сколько будет 18 + 12?", "30"), ("Сколько будет 60 - 25?", "35"), ("Сколько будет 8 * 9?", "72"),
    ("Сколько будет 81 / 9?", "9"), ("Сколько будет 27 + 13?", "40"), ("Сколько будет 100 - 37?", "63"),
    ("Сколько будет 11 * 11?", "121"), ("Сколько будет 144 / 12?", "12"), ("Сколько будет 35 + 15?", "50"),
    ("Сколько будет 90 - 45?", "45"), ("Сколько будет 12 * 4?", "48"), ("Сколько будет 96 / 8?", "12"),
    ("Сколько будет 44 + 16?", "60"), ("Сколько будет 75 - 30?", "45"), ("Сколько будет 13 * 3?", "39"),
    ("Сколько будет 84 / 7?", "12"), ("Сколько будет 29 + 21?", "50"), ("Сколько будет 70 - 28?", "42"),
    ("Сколько будет 15 * 4?", "60"), ("Сколько будет 108 / 9?", "12"), ("Сколько будет 38 + 22?", "60"),
    ("Сколько будет 80 - 36?", "44"), ("Сколько будет 14 * 5?", "70"), ("Сколько будет 132 / 11?", "12"),
    ("Сколько будет 47 + 23?", "70"), ("Сколько будет 95 - 48?", "47"), ("Сколько будет 16 * 4?", "64"),
    ("Сколько будет 120 / 10?", "12"), ("Сколько будет 55 + 25?", "80"), ("Сколько будет 110 - 55?", "55"),
    ("Сколько будет 17 * 3?", "51"), ("Сколько будет 150 / 15?", "10"), ("Сколько будет 66 + 34?", "100"),
    ("Сколько будет 125 - 75?", "50"), ("Сколько будет 18 * 5?", "90"), ("Сколько будет 180 / 18?", "10"),
    ("Сколько будет 77 + 23?", "100"), ("Сколько будет 140 - 60?", "80"), ("Сколько будет 19 * 4?", "76"),
    ("Сколько будет 200 / 20?", "10"), ("Сколько будет 88 + 12?", "100"), ("Сколько будет 160 - 70?", "90"),
    ("Сколько будет 21 * 3?", "63"), ("Сколько будет 210 / 21?", "10"), ("Сколько будет 99 + 1?", "100"),
    ("Сколько будет 175 - 75?", "100"), ("Сколько будет 22 * 4?", "88"), ("Сколько будет 240 / 24?", "10"),
    ("Сколько будет 111 + 89?", "200"), ("Сколько будет 190 - 90?", "100"), ("Сколько будет 25 * 4?", "100"),
    ("Сколько будет 300 / 30?", "10"), ("Сколько будет 123 + 77?", "200"), ("Сколько будет 250 - 150?", "100"),
    ("Сколько будет 32 * 3?", "96"), ("Сколько будет 360 / 36?", "10"), ("Сколько будет 150 + 50?", "200"),
    ("Сколько будет 400 - 200?", "200"),
]

# ==================== ХРАНИЛИЩА ====================
def load_json(path: str, default):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return default
    return default

def save_json(path: str, data) -> None:
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except OSError as e:
        print(f"⚠️ Не удалось сохранить {path}: {e}")

warns = load_json(WARN_FILE, {})
temp_punishments = load_json(TEMP_FILE, [])
mod_stats = load_json(STATS_FILE, {})
levels = load_json(LEVELS_FILE, {})
self_roles = load_json(ROLES_FILE, {})
config = load_json(CONFIG_FILE, {
    "triggers": {"спасибо": "❤️"},
    "antispam_limit": 5, "antispam_window": 3, "antispam_mute": 10,
    "warn_mute_threshold": 3, "warn_ban_threshold": 5,
    "warn_mute_minutes": 60, "warn_ban_hours": 24,
})
events_data = load_json(EVENTS_FILE, {})
blacklist = load_json(BLACKLIST_FILE, [])
economy = load_json(ECONOMY_FILE, {})
achievements = load_json(ACHIEVEMENTS_FILE, {})
templates = load_json(TEMPLATES_FILE, {})
daily_stats = load_json(DAILY_STATS_FILE, {})

# ==================== АНТИСПАМ / АНТИ-РЕЙД ====================
spam_tracker = {}
join_tracker = []
raid_shield_until = 0

# ==================== ЛОГИРОВАНИЕ ====================
async def log_action(guild: lolka.Guild, title: str, description: str, color: lolka.Color = lolka.Color.blue(), fields: dict = None, channel_name: str = None) -> None:
    channel = lolka.utils.get(guild.text_channels, name=channel_name or LOG_CHANNEL_NAME)
    if not channel:
        return
    embed = lolka.Embed(title=title, description=description, color=color, timestamp=datetime.utcnow())
    if fields:
        for name, value in fields.items():
            embed.add_field(name=name, value=value, inline=True)
    try:
        await channel.send(embed=embed)
    except (lolka.Forbidden, lolka.HTTPException):
        pass

def track_mod(guild_id: int, mod_id: int, action: str) -> None:
    key = f"{guild_id}:{mod_id}"
    mod_stats.setdefault(key, {"ban": 0, "mute": 0, "warn": 0, "clear": 0})
    mod_stats[key][action] = mod_stats[key].get(action, 0) + 1
    save_json(STATS_FILE, mod_stats)

def today_key() -> str:
    return datetime.utcnow().strftime("%Y-%m-%d")

def bump_daily(guild_id: int, field: str, amount: int = 1) -> None:
    key = f"{guild_id}:{today_key()}"
    daily_stats.setdefault(key, {"messages": 0, "joins": 0, "leaves": 0})
    daily_stats[key][field] = daily_stats[key].get(field, 0) + amount
    save_json(DAILY_STATS_FILE, daily_stats)

# ==================== ПРОВЕРКА РОЛЕЙ ====================
def has_allowed_role():
    async def predicate(interaction: lolka.Interaction) -> bool:
        if interaction.user == interaction.guild.owner:
            return True
        user_roles = [role.name for role in interaction.user.roles]
        return any(name in user_roles for name in ALLOWED_ROLE_NAMES)
    return app_commands.check(predicate)

# ==================== XP / УРОВНИ / ЭКОНОМИКА ====================
def xp_for_level(level: int) -> int:
    return 100 + (level - 1) * 50

async def add_xp(member: lolka.Member) -> None:
    key = f"{member.guild.id}:{member.id}"
    data = levels.setdefault(key, {"xp": 0, "level": 1, "last": 0})
    now = int(datetime.utcnow().timestamp())
    if now - data.get("last", 0) < 60:
        return
    data["last"] = now
    data["xp"] += random.randint(5, 15)
    while data["xp"] >= xp_for_level(data["level"]):
        data["xp"] -= xp_for_level(data["level"])
        data["level"] += 1
        role = lolka.utils.get(member.guild.roles, name=f"Уровень {data['level']}")
        if role:
            try:
                await member.add_roles(role, reason="Повышение уровня")
            except lolka.Forbidden:
                pass
        try:
            await member.send(f"🎉 Вы достигли **{data['level']}** уровня!")
        except (lolka.Forbidden, lolka.HTTPException):
            pass
        await grant_achievement(member, f"level_{data['level']}", f"Достигнут {data['level']} уровень")
    save_json(LEVELS_FILE, levels)

def add_coins(guild_id: int, user_id: int, amount: int) -> int:
    key = f"{guild_id}:{user_id}"
    economy.setdefault(key, {"coins": 0, "last_daily": 0, "streak": 0})
    economy[key]["coins"] = economy[key].get("coins", 0) + amount
    save_json(ECONOMY_FILE, economy)
    return economy[key]["coins"]

def get_coins(guild_id: int, user_id: int) -> int:
    return economy.get(f"{guild_id}:{user_id}", {}).get("coins", 0)

async def grant_achievement(member: lolka.Member, code: str, title: str) -> None:
    key = f"{member.guild.id}:{member.id}"
    user_ach = achievements.setdefault(key, [])
    if code in user_ach:
        return
    user_ach.append(code)
    save_json(ACHIEVEMENTS_FILE, achievements)
    channel = lolka.utils.get(member.guild.text_channels, name=ACHIEVEMENT_CHANNEL_NAME)
    if channel:
        try:
            await channel.send(f"🏆 {member.mention} получил достижение **{title}**!")
        except lolka.HTTPException:
            pass

# ==================== БОТ ====================
class LolkaBot(commands.Bot):
    def __init__(self) -> None:
        super().__init__(command_prefix='!', intents=intents)

    async def setup_hook(self) -> None:
        for v in [TicketPanelView(), TicketCloseView(), RoleSelectView(), ApplicationPanelView(),
                  RoleApplicationPanelView(), ReportPanelView(), GiveawayView(), PollView(),
                  VerifyView(), ColorRoleView(), NotifyRoleView(), HobbyRoleView(),
                  ShopView()]:
            self.add_view(v)
        await self.tree.sync()
        self.reminder_loop.start()
        self.temp_check.start()
        print("✅ Команды синхронизированы")

    @tasks.loop(minutes=1)
    async def reminder_loop(self) -> None:
        now = datetime.utcnow()
        for ev_id, ev in list(events_data.items()):
            if not ev.get("reminded") and datetime.fromisoformat(ev["time"]) - now <= timedelta(minutes=15):
                ev["reminded"] = True
                guild = bot.get_guild(ev["guild"])
                if guild:
                    channel = guild.get_channel(ev["channel"])
                    if channel:
                        try:
                            await channel.send(f"🔔 Напоминание: ивент **{ev['name']}** начнётся через 15 минут!")
                        except lolka.HTTPException:
                            pass
        save_json(EVENTS_FILE, events_data)

    @tasks.loop(minutes=1)
    async def temp_check(self) -> None:
        now = int(datetime.utcnow().timestamp())
        changed = False
        for item in list(temp_punishments):
            if item["until"] <= now:
                guild = bot.get_guild(item["guild"])
                if guild:
                    member = guild.get_member(item["user"])
                    if member:
                        try:
                            if item["type"] == "mute":
                                await member.timeout(None, reason="Темп-мут истёк")
                            elif item["type"] == "ban":
                                await guild.unban(lolka.Object(id=item["user"]), reason="Темп-бан истёк")
                            elif item["type"] == "role":
                                role = guild.get_role(item["role"])
                                if role:
                                    await member.remove_roles(role, reason="Темп-роль истекла")
                        except (lolka.Forbidden, lolka.HTTPException):
                            pass
                temp_punishments.remove(item)
                changed = True
        if changed:
            save_json(TEMP_FILE, temp_punishments)

    @tasks.loop(hours=168)
    async def weekly_report(self) -> None:
        for guild in bot.guilds:
            channel = lolka.utils.get(guild.text_channels, name=LOG_CHANNEL_NAME)
            if not channel:
                continue
            total = {"ban": 0, "mute": 0, "warn": 0, "clear": 0}
            for k, v in mod_stats.items():
                if k.startswith(f"{guild.id}:"):
                    for f in total:
                        total[f] += v.get(f, 0)
            embed = lolka.Embed(title="📊 Недельный отчёт модерации", color=lolka.Color.blue(), timestamp=datetime.utcnow())
            embed.add_field(name="Баны", value=str(total["ban"]), inline=True)
            embed.add_field(name="Мюты", value=str(total["mute"]), inline=True)
            embed.add_field(name="Варны", value=str(total["warn"]), inline=True)
            embed.add_field(name="Очистки", value=str(total["clear"]), inline=True)
            try:
                await channel.send(embed=embed)
            except lolka.HTTPException:
                pass

bot = LolkaBot()
bot.giveaway_participants = {}
bot.poll_votes = {}

@bot.event
async def on_ready() -> None:
    print(f"🤖 Бот запущен как {bot.user} (ID: {bot.user.id})")
    if not bot.weekly_report.is_running():
        bot.weekly_report.start()

# ==================== СОБЫТИЯ ====================
@bot.event
async def on_member_join(member: lolka.Member) -> None:
    global raid_shield_until
    bump_daily(member.guild.id, "joins")
    await log_action(member.guild, "📥 Участник зашёл", f"{member.mention} ({member})", lolka.Color.green(),
                     {"ID": str(member.id), "Аккаунт создан": member.created_at.strftime("%d.%m.%Y")})
    verify_role = lolka.utils.get(member.guild.roles, name=VERIFY_ROLE_NAME)
    if verify_role:
        try:
            await member.add_roles(verify_role, reason="Верификация")
        except lolka.Forbidden:
            pass
    key = f"{member.guild.id}:{member.id}"
    for rname in self_roles.get(key, []):
        role = lolka.utils.get(member.guild.roles, name=rname)
        if role and role < member.guild.me.top_role:
            try:
                await member.add_roles(role, reason="Восстановление ролей")
            except lolka.Forbidden:
                pass
    now = datetime.utcnow().timestamp()
    join_tracker.append(now)
    join_tracker[:] = [t for t in join_tracker if now - t < 60]
    if len(join_tracker) >= 8 and now > raid_shield_until:
        raid_shield_until = now + 600
        try:
            old = member.guild.verification_level
            await member.guild.edit(verification_level=lolka.VerificationLevel.highest)
            await log_action(member.guild, "⚠️ Возможный рейд",
                             f"За 60 сек зашло {len(join_tracker)} человек. Уровень верификации поднят на 10 минут.",
                             lolka.Color.red())
            await asyncio.sleep(600)
            await member.guild.edit(verification_level=old)
        except lolka.Forbidden:
            pass

@bot.event
async def on_member_remove(member: lolka.Member) -> None:
    bump_daily(member.guild.id, "leaves")
    await log_action(member.guild, "📤 Участник вышел", f"{member} ({member.mention})", lolka.Color.red(), {"ID": str(member.id)})

@bot.event
async def on_message(message: lolka.Message) -> None:
    if message.author.bot or not message.guild:
        return
    bump_daily(message.guild.id, "messages")
    await add_xp(message.author)
    add_coins(message.guild.id, message.author.id, random.randint(1, 3))
    for trigger, reaction in config.get("triggers", {}).items():
        if trigger.lower() in message.content.lower():
            try:
                await message.add_reaction(reaction)
            except lolka.HTTPException:
                pass
            break
    low = message.content.lower()
    for word in blacklist:
        if word.lower() in low:
            try:
                await message.delete()
                await message.channel.send(f"🚫 {message.author.mention}, это слово запрещено.", delete_after=5)
                c = add_warn(message.guild.id, message.author.id, bot.user.id, f"Чёрный список: {word}")
                await log_action(message.guild, "🚫 Чёрный список",
                                 f"{message.author.mention} — слово `{word}`", lolka.Color.dark_red(),
                                 {"Всего варнов": str(c)})
            except lolka.Forbidden:
                pass
            return
    uid = message.author.id
    now = datetime.utcnow().timestamp()
    spam_tracker.setdefault(uid, [])
    spam_tracker[uid] = [t for t in spam_tracker[uid] if now - t < config.get("antispam_window", 3)]
    spam_tracker[uid].append(now)
    if len(spam_tracker[uid]) > config.get("antispam_limit", 5):
        try:
            await message.author.timeout(timedelta(minutes=config.get("antispam_mute", 10)), reason="Антиспам")
            await message.channel.send(f"🔇 {message.author.mention} замучен за спам.")
            await log_action(message.guild, "🛡️ Антиспам", f"{message.author.mention} замучен", lolka.Color.dark_red())
        except lolka.Forbidden:
            pass
        spam_tracker[uid] = []
    await bot.process_commands(message)

@bot.event
async def on_message_delete(message: lolka.Message) -> None:
    if message.author.bot or not message.guild:
        return
    await log_action(message.guild, "🗑️ Сообщение удалено", f"В канале {message.channel.mention}", lolka.Color.orange(),
                     {"Автор": message.author.mention, "Текст": (message.content[:1000] or "*пусто*")})

@bot.event
async def on_message_edit(before: lolka.Message, after: lolka.Message) -> None:
    if before.author.bot or not before.guild or before.content == after.content:
        return
    await log_action(before.guild, "✏️ Сообщение изменено", f"В канале {before.channel.mention}", lolka.Color.yellow(),
                     {"Автор": before.author.mention, "Было": (before.content[:500] or "*пусто*"), "Стало": (after.content[:500] or "*пусто*")})

@bot.event
async def on_guild_channel_create(channel: lolka.abc.GuildChannel) -> None:
    await log_action(channel.guild, "📁 Канал создан", f"{channel.mention} (`{channel.name}`)", lolka.Color.green(), {"Тип": str(channel.type)})

@bot.event
async def on_guild_channel_delete(channel: lolka.abc.GuildChannel) -> None:
    await log_action(channel.guild, "📁 Канал удалён", f"`{channel.name}`", lolka.Color.red(), {"Тип": str(channel.type)})

@bot.event
async def on_member_update(before: lolka.Member, after: lolka.Member) -> None:
    added = set(after.roles) - set(before.roles)
    removed = set(before.roles) - set(after.roles)
    for role in added:
        await log_action(after.guild, "🎭 Роль выдана", f"{after.mention} получил {role.mention}", lolka.Color.purple())
    for role in removed:
        await log_action(after.guild, "🎭 Роль снята", f"С {after.mention} снята {role.mention}", lolka.Color.greyple())

@bot.event
async def on_voice_state_update(member: lolka.Member, before: lolka.VoiceState, after: lolka.VoiceState) -> None:
    if member.bot:
        return
    if before.channel is None and after.channel is not None:
        await log_action(member.guild, "🔊 Голосовой вход", f"{member.mention} зашёл в {after.channel.mention}", lolka.Color.green(), channel_name=VOICE_LOG_CHANNEL_NAME)
    elif before.channel is not None and after.channel is None:
        await log_action(member.guild, "🔈 Голосовой выход", f"{member.mention} вышел из {before.channel.name}", lolka.Color.red(), channel_name=VOICE_LOG_CHANNEL_NAME)
    elif before.channel != after.channel:
        await log_action(member.guild, "🔀 Смена канала", f"{member.mention}: {before.channel.name} → {after.channel.name}", lolka.Color.blue(), channel_name=VOICE_LOG_CHANNEL_NAME)
    if before.self_mute != after.self_mute:
        state = "выключил" if after.self_mute else "включил"
        await log_action(member.guild, "🎙️ Микрофон", f"{member.mention} {state} микрофон", lolka.Color.greyple(), channel_name=VOICE_LOG_CHANNEL_NAME)

# ==================== ВЕРИФИКАЦИЯ ====================
class VerifyModal(ui.Modal, title="Верификация"):
    def __init__(self, question: str, answer: str) -> None:
        super().__init__()
        self.question = question
        self.correct = answer
        self.answer = ui.TextInput(label=question, placeholder="Введите ответ", max_length=5)
        self.add_item(self.answer)

    async def on_submit(self, interaction: lolka.Interaction) -> None:
        if self.answer.value.strip() != self.correct:
            await interaction.response.send_message("❌ Неверно. Попробуйте ещё раз.", ephemeral=True)
            return
        verify_role = lolka.utils.get(interaction.guild.roles, name=VERIFY_ROLE_NAME)
        member_role = lolka.utils.get(interaction.guild.roles, name=MEMBER_ROLE_NAME)
        try:
            if verify_role:
                await interaction.user.remove_roles(verify_role, reason="Верификация пройдена")
            if member_role:
                await interaction.user.add_roles(member_role, reason="Верификация пройдена")
            await interaction.response.send_message("✅ Верификация пройдена! Добро пожаловать.", ephemeral=True)
            await log_action(interaction.guild, "✅ Верификация пройдена",
                             f"{interaction.user.mention} ({interaction.user}) прошёл верификацию",
                             lolka.Color.green(),
                             {"ID": str(interaction.user.id),
                              "Аккаунт создан": interaction.user.created_at.strftime("%d.%m.%Y"),
                              "Вопрос": self.question})
            await grant_achievement(interaction.user, "verified", "Прошёл верификацию")
        except lolka.Forbidden:
            await interaction.response.send_message("❌ Ошибка прав.", ephemeral=True)

class VerifyView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.button(label="Я не бот", style=lolka.ButtonStyle.success, emoji="✅", custom_id="verify_button")
    async def verify(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        q, a = random.choice(VERIFY_QUESTIONS)
        await interaction.response.send_modal(VerifyModal(q, a))

# ==================== САМОСТОЯТЕЛЬНЫЕ РОЛИ ====================
class ColorRoleView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.select(placeholder="Цветная роль...", min_values=1, max_values=1, custom_id="color_role",
               options=[lolka.SelectOption(label="Красный", value="🔴 Красный", emoji="🔴"),
                        lolka.SelectOption(label="Зелёный", value="🟢 Зелёный", emoji="🟢"),
                        lolka.SelectOption(label="Синий", value="🔵 Синий", emoji="🔵")])
    async def pick(self, interaction: lolka.Interaction, select: ui.Select) -> None:
        role = lolka.utils.get(interaction.guild.roles, name=select.values[0])
        if not role:
            await interaction.response.send_message("❌ Роль не найдена.", ephemeral=True)
            return
        for r in interaction.user.roles:
            if r.name in ["🔴 Красный", "🟢 Зелёный", "🔵 Синий"] and r != role:
                try:
                    await interaction.user.remove_roles(r)
                except lolka.Forbidden:
                    pass
        try:
            await interaction.user.add_roles(role)
            key = f"{interaction.guild.id}:{interaction.user.id}"
            self_roles[key] = [r for r in self_roles.get(key, []) if r not in ["🔴 Красный", "🟢 Зелёный", "🔵 Синий"]] + [role.name]
            save_json(ROLES_FILE, self_roles)
            await interaction.response.send_message(f"✅ Выбрана роль {role.mention}.", ephemeral=True)
        except lolka.Forbidden:
            await interaction.response.send_message("❌ Нет прав.", ephemeral=True)

class NotifyRoleView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.select(placeholder="Уведомления...", min_values=1, max_values=2, custom_id="notify_role",
               options=[lolka.SelectOption(label="Новости", value="📢 Новости", emoji="📢"),
                        lolka.SelectOption(label="Ивенты", value="🎉 Ивенты", emoji="🎉")])
    async def pick(self, interaction: lolka.Interaction, select: ui.Select) -> None:
        key = f"{interaction.guild.id}:{interaction.user.id}"
        saved = self_roles.setdefault(key, [])
        for val in select.values:
            role = lolka.utils.get(interaction.guild.roles, name=val)
            if role and role not in interaction.user.roles:
                try:
                    await interaction.user.add_roles(role)
                    if role.name not in saved:
                        saved.append(role.name)
                except lolka.Forbidden:
                    pass
        save_json(ROLES_FILE, self_roles)
        await interaction.response.send_message("✅ Уведомления обновлены.", ephemeral=True)

class HobbyRoleView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.select(placeholder="Хобби...", min_values=1, max_values=2, custom_id="hobby_role",
               options=[lolka.SelectOption(label="Геймер", value="🎮 Геймер", emoji="🎮"),
                        lolka.SelectOption(label="Художник", value="🎨 Художник", emoji="🎨")])
    async def pick(self, interaction: lolka.Interaction, select: ui.Select) -> None:
        key = f"{interaction.guild.id}:{interaction.user.id}"
        saved = self_roles.setdefault(key, [])
        for val in select.values:
            role = lolka.utils.get(interaction.guild.roles, name=val)
            if role and role not in interaction.user.roles:
                try:
                    await interaction.user.add_roles(role)
                    if role.name not in saved:
                        saved.append(role.name)
                except lolka.Forbidden:
                    pass
        save_json(ROLES_FILE, self_roles)
        await interaction.response.send_message("✅ Хобби-роли обновлены.", ephemeral=True)

# ==================== МАГАЗИН ====================
SHOP_ITEMS = {
    "VIP": {"price": 500, "role": "VIP", "desc": "Роль VIP на сервере"},
    "Цветной ник": {"price": 300, "role": "🎨 Цветной ник", "desc": "Цветная роль в списке"},
    "Кастомный эмодзи": {"price": 1000, "role": None, "desc": "Свой эмодзи на сервере (заявка)"},
}

class ShopView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.select(placeholder="Купить...", min_values=1, max_values=1, custom_id="shop_select",
               options=[lolka.SelectOption(label=f"{name} — {v['price']} монет", value=name, description=v["desc"])
                        for name, v in SHOP_ITEMS.items()])
    async def buy(self, interaction: lolka.Interaction, select: ui.Select) -> None:
        name = select.values[0]
        item = SHOP_ITEMS[name]
        bal = get_coins(interaction.guild.id, interaction.user.id)
        if bal < item["price"]:
            await interaction.response.send_message(f"❌ Не хватает монет. У вас {bal}.", ephemeral=True)
            return
        add_coins(interaction.guild.id, interaction.user.id, -item["price"])
        if item["role"]:
            role = lolka.utils.get(interaction.guild.roles, name=item["role"])
            if role and role < interaction.guild.me.top_role:
                try:
                    await interaction.user.add_roles(role, reason="Покупка в магазине")
                except lolka.Forbidden:
                    pass
        await interaction.response.send_message(f"✅ Куплено: **{name}** за {item['price']} монет.", ephemeral=True)

# ==================== ТИКЕТЫ ====================
class TicketCloseView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.button(label="Закрыть тикет", style=lolka.ButtonStyle.danger, emoji="🔒", custom_id="close_ticket")
    async def close_ticket(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        is_mod = interaction.user == interaction.guild.owner or any(r.name in SUPPORT_ROLE_NAMES for r in interaction.user.roles)
        is_owner = interaction.channel.topic == f"ticket_owner:{interaction.user.id}"
        if not (is_mod or is_owner):
            await interaction.response.send_message("❌ Вы не можете закрыть этот тикет.", ephemeral=True)
            return
        await interaction.response.send_message("🔒 Тикет будет закрыт через 5 секунд...")
        lines = []
        async for msg in interaction.channel.history(limit=500, oldest_first=True):
            lines.append(f"<p><b>{html.escape(str(msg.author))}</b> [{msg.created_at.strftime('%d.%m.%Y %H:%M')}]: {html.escape(msg.content)}</p>")
        transcript = "<html><body><h2>Транскрипт тикета</h2>" + "".join(lines) + "</body></html>"
        file = lolka.File(fp=io.BytesIO(transcript.encode()), filename=f"transcript-{interaction.channel.name}.html")
        log_ch = lolka.utils.get(interaction.guild.text_channels, name=LOG_CHANNEL_NAME)
        if log_ch:
            try:
                await log_ch.send(content=f"📄 Транскрипт {interaction.channel.mention}", file=file)
            except lolka.HTTPException:
                pass
        await asyncio.sleep(5)
        try:
            await interaction.channel.delete(reason=f"Тикет закрыт {interaction.user}")
        except lolka.Forbidden:
            pass

class TicketPanelView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.button(label="Создать тикет", style=lolka.ButtonStyle.success, emoji="📩", custom_id="create_ticket")
    async def create_ticket(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        guild = interaction.guild
        existing = lolka.utils.get(guild.text_channels, topic=f"ticket_owner:{interaction.user.id}")
        if existing:
            await interaction.response.send_message(f"❌ У вас уже есть тикет: {existing.mention}", ephemeral=True)
            return
        category = lolka.utils.get(guild.categories, name=TICKET_CATEGORY_NAME) or await guild.create_category(TICKET_CATEGORY_NAME)
        overwrites = {guild.default_role: lolka.PermissionOverwrite(view_channel=False),
                      interaction.user: lolka.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True),
                      guild.me: lolka.PermissionOverwrite(view_channel=True, send_messages=True, manage_channels=True)}
        for n in SUPPORT_ROLE_NAMES:
            r = lolka.utils.get(guild.roles, name=n)
            if r:
                overwrites[r] = lolka.PermissionOverwrite(view_channel=True, send_messages=True, read_message_history=True)
        channel = await guild.create_text_channel(name=f"тикет-{interaction.user.name}", category=category, overwrites=overwrites, topic=f"ticket_owner:{interaction.user.id}")
        await channel.send(content=interaction.user.mention, embed=lolka.Embed(title="📩 Тикет создан", description="Опишите проблему.", color=lolka.Color.green()), view=TicketCloseView())
        await interaction.response.send_message(f"✅ Тикет: {channel.mention}", ephemeral=True)

# ==================== РЕПОРТЫ ====================
class ReportModal(ui.Modal, title="Репорт"):
    target = ui.TextInput(label="На кого жалоба?", placeholder="Имя или ID", max_length=100)
    reason = ui.TextInput(label="Причина", style=lolka.TextStyle.paragraph, max_length=500)
    proof = ui.TextInput(label="Доказательства (ссылка)", max_length=300, required=False)

    async def on_submit(self, interaction: lolka.Interaction) -> None:
        channel = lolka.utils.get(interaction.guild.text_channels, name=REPORT_CHANNEL_NAME)
        if not channel:
            await interaction.response.send_message(f"❌ Канал #{REPORT_CHANNEL_NAME} не найден.", ephemeral=True)
            return
        embed = lolka.Embed(title="🚨 Новый репорт", color=lolka.Color.red())
        embed.add_field(name="Отправитель", value=interaction.user.mention, inline=False)
        embed.add_field(name="На кого", value=self.target.value, inline=True)
        embed.add_field(name="Доказательства", value=self.proof.value or "Не указаны", inline=True)
        embed.add_field(name="Причина", value=self.reason.value, inline=False)
        await channel.send(embed=embed, view=ReportReviewView())
        await interaction.response.send_message("✅ Репорт отправлен!", ephemeral=True)

class ReportReviewView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)
    def _is_mod(self, i): return i.user == i.guild.owner or any(r.name in SUPPORT_ROLE_NAMES for r in i.user.roles)

    @ui.button(label="Принять", style=lolka.ButtonStyle.success, emoji="✅")
    async def accept(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        if not self._is_mod(interaction):
            await interaction.response.send_message("❌ Только модераторы.", ephemeral=True); return
        embed = interaction.message.embeds[0]
        embed.color = lolka.Color.green()
        embed.add_field(name="Статус", value=f"✅ Принят — {interaction.user.mention}", inline=False)
        await interaction.message.edit(embed=embed, view=None)
        await interaction.response.send_message("✅ Принят.", ephemeral=True)

    @ui.button(label="Отклонить", style=lolka.ButtonStyle.danger, emoji="❌")
    async def reject(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        if not self._is_mod(interaction):
            await interaction.response.send_message("❌ Только модераторы.", ephemeral=True); return
        embed = interaction.message.embeds[0]
        embed.color = lolka.Color.greyple()
        embed.add_field(name="Статус", value=f"❌ Отклонён — {interaction.user.mention}", inline=False)
        await interaction.message.edit(embed=embed, view=None)
        await interaction.response.send_message("❌ Отклонён.", ephemeral=True)

class ReportPanelView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.button(label="Отправить репорт", style=lolka.ButtonStyle.danger, emoji="🚨", custom_id="report_button")
    async def report(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        await interaction.response.send_modal(ReportModal())

# ==================== ВАРНЫ ====================
def add_warn(g, u, m, r):
    k = f"{g}:{u}"
    warns.setdefault(k, []).append({"moderator": m, "reason": r, "timestamp": datetime.utcnow().isoformat()})
    save_json(WARN_FILE, warns)
    return len(warns[k])

def get_warns(g, u): return warns.get(f"{g}:{u}", [])

def clear_warns(g, u):
    k = f"{g}:{u}"
    c = len(warns.get(k, []))
    warns.pop(k, None)
    save_json(WARN_FILE, warns)
    return c

def remove_warn(g, u, idx):
    k = f"{g}:{u}"
    lst = warns.get(k, [])
    if 0 <= idx < len(lst):
        lst.pop(idx)
        save_json(WARN_FILE, warns)
        return True
    return False

# ==================== РОЗЫГРЫШ / ОПРОС ====================
class GiveawayView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.button(label="Участвовать", style=lolka.ButtonStyle.success, emoji="🎉", custom_id="giveaway_join")
    async def join(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        if interaction.user.id in bot.giveaway_participants.get(interaction.message.id, set()):
            await interaction.response.send_message("❌ Уже участвуете!", ephemeral=True); return
        bot.giveaway_participants.setdefault(interaction.message.id, set()).add(interaction.user.id)
        await interaction.response.send_message(f"✅ Участвуете! Всего: {len(bot.giveaway_participants[interaction.message.id])}", ephemeral=True)

class PollView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.button(label="Да", style=lolka.ButtonStyle.success, emoji="👍", custom_id="poll_yes")
    async def yes(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        await self._vote(interaction, "yes")

    @ui.button(label="Нет", style=lolka.ButtonStyle.danger, emoji="👎", custom_id="poll_no")
    async def no(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        await self._vote(interaction, "no")

    async def _vote(self, interaction, choice):
        votes = bot.poll_votes.setdefault(interaction.message.id, {"yes": set(), "no": set()})
        votes["yes"].discard(interaction.user.id); votes["no"].discard(interaction.user.id)
        votes[choice].add(interaction.user.id)
        embed = interaction.message.embeds[0]
        for i, f in enumerate(embed.fields):
            if f.name == "👍 Да": embed.set_field_at(i, name="👍 Да", value=str(len(votes["yes"])), inline=True)
            elif f.name == "👎 Нет": embed.set_field_at(i, name="👎 Нет", value=str(len(votes["no"])), inline=True)
        await interaction.message.edit(embed=embed)
        await interaction.response.send_message(f"✅ Голос: {choice}", ephemeral=True)

# ==================== МАССОВЫЕ ДЕЙСТВИЯ ====================
class MassBanConfirmView(ui.View):
    def __init__(self, ids, reason):
        super().__init__(timeout=60)
        self.ids = ids
        self.reason = reason

    @ui.button(label="Да, забанить", style=lolka.ButtonStyle.danger, emoji="🔨")
    async def confirm(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        if not (interaction.user == interaction.guild.owner or any(r.name in SUPPORT_ROLE_NAMES for r in interaction.user.roles)):
            await interaction.response.send_message("❌ Только модераторы.", ephemeral=True); return
        ok = 0
        for uid in self.ids:
            try:
                await interaction.guild.ban(lolka.Object(id=uid), reason=self.reason)
                ok += 1
            except lolka.HTTPException:
                pass
        await interaction.response.send_message(f"✅ Забанено {ok} из {len(self.ids)}.")
        await log_action(interaction.guild, "🔨 Массовый бан", f"Забанено {ok} пользователей", lolka.Color.dark_red())

    @ui.button(label="Отмена", style=lolka.ButtonStyle.secondary)
    async def cancel(self, interaction: lolka.Interaction, button: ui.Button) -> None:
        await interaction.response.edit_message(content="❌ Отменено.", view=None)

# ==================== МЕНЮ РОЛЕЙ ====================
class RoleSelectView(ui.View):
    def __init__(self) -> None:
        super().__init__(timeout=None)

    @ui.select(placeholder="Выберите роль...", min_values=1, max_values=1,
               options=[lolka.SelectOption(label="Участник", value="Участник", emoji="👤"),
                        lolka.SelectOption(label="Модератор Сервера", value="Модератор Сервера", emoji="🛡️"),
                        lolka.SelectOption(label="Администратор", value="Администратор", emoji="👑")],
               custom_id="role_select")
    async def role_select(self, interaction: lolka.Interaction, select: ui.Select) -> None:
        role = lolka.utils.get(interaction.guild.roles, name=select.values[0])
        if not role or role >= interaction.guild.me.top_role:
            await interaction.response.send_message("❌ Роль недоступна.", ephemeral=True); return
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"✅ Снята {role.mention}.", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"✅ Выдана {role.mention}.", ephemeral=True)

# ==================== ЗАЯВКИ НА РОЛЬ ====================
class RoleApplicationModal(ui.Modal, title="Заявка на роль"):
    def __init__(self, role_name: str) -> None:
        super().__init__()
        self.role_name = role_name
        self.reason = ui.TextInput(label=f"Почему «{role_name}»?", style=lolka.TextStyle.paragraph, max_length=500)
        self.experience = ui.TextInput(label="Опыт", max_length=300, required=False)
        self.add_item(self.reason); self.add_item(self.experience)

    async def on_submit(self, interaction):
        ch = lolka.utils.get(interaction.guild.text_channels, name=ROLE_APPLICATION_CHANNEL_NAME)
        if not ch:
            await interaction.response.send_message("❌ Канал не найден.", ephemeral=True); return
        e = lolka.Embed(title="📝 Заявка на роль", color=lolka.Color.blurple())
        e.add_field(name="Пользователь", value=interaction.user.mention, inline=False)
        e.add_field(name="Роль", value=self.role_name, inline=True)
        e.add_field(name="Опыт", value=self.experience.value or "—", inline=True)
        e.add_field(name="Причина", value=self.reason.value, inline=False)
        e.set_footer(text=f"ID: {interaction.user.id}")
        await ch.send(embed=e, view=RoleApplicationReviewView(interaction.user.id, self.role_name))
        await interaction.response.send_message("✅ Отправлено!", ephemeral=True)

class RoleApplicationReviewView(ui.View):
    def __init__(self, aid, rn):
        super().__init__(timeout=None); self.aid = aid; self.rn = rn
    def _is_mod(self, i): return i.user == i.guild.owner or any(r.name in SUPPORT_ROLE_NAMES for r in i.user.roles)

    @ui.button(label="Одобрить", style=lolka.ButtonStyle.success, emoji="✅")
    async def approve(self, interaction, button):
        if not self._is_mod(interaction):
            await interaction.response.send_message("❌ Только модераторы.", ephemeral=True); return
        applicant = interaction.guild.get_member(self.aid)
        role = lolka.utils.get(interaction.guild.roles, name=self.rn)
        if not role or not applicant or role >= interaction.guild.me.top_role:
            await interaction.response.send_message("❌ Нельзя выдать.", ephemeral=True); return
        await applicant.add_roles(role, reason="Заявка одобрена")
        embed = interaction.message.embeds[0]; embed.color = lolka.Color.green()
        embed.add_field(name="Статус", value=f"✅ {interaction.user.mention}", inline=False)
        await interaction.message.edit(embed=embed, view=None)
        await interaction.response.send_message("✅ Одобрено.", ephemeral=True)

    @ui.button(label="Отклонить", style=lolka.ButtonStyle.danger, emoji="❌")
    async def reject(self, interaction, button):
        if not self._is_mod(interaction):
            await interaction.response.send_message("❌ Только модераторы.", ephemeral=True); return
        embed = interaction.message.embeds[0]; embed.color = lolka.Color.red()
        embed.add_field(name="Статус", value=f"❌ {interaction.user.mention}", inline=False)
        await interaction.message.edit(embed=embed, view=None)
        await interaction.response.send_message("❌ Отклонено.", ephemeral=True)

class RoleApplicationSelect(ui.Select):
    def __init__(self):
        super().__init__(placeholder="Выберите роль...", min_values=1, max_values=1,
                         options=[lolka.SelectOption(label="Модератор Сервера", value="Модератор Сервера", emoji="🛡️"),
                                  lolka.SelectOption(label="Администратор", value="Администратор", emoji="👑")],
                         custom_id="role_apply_select")
    async def callback(self, interaction):
        await interaction.response.send_modal(RoleApplicationModal(self.values[0]))

class RoleApplicationPanelView(ui.View):
    def __init__(self):
        super().__init__(timeout=None); self.add_item(RoleApplicationSelect())

# ==================== ОБЩАЯ СИСТЕМА ЗАЯВОК ====================
class ApplicationModal(ui.Modal, title="Заявка"):
    name = ui.TextInput(label="Имя", max_length=50)
    age = ui.TextInput(label="Возраст", max_length=3)
    reason = ui.TextInput(label="Почему?", style=lolka.TextStyle.paragraph, max_length=500)

    async def on_submit(self, interaction):
        ch = lolka.utils.get(interaction.guild.text_channels, name=APPLICATION_CHANNEL_NAME)
        if not ch:
            await interaction.response.send_message("❌ Канал не найден.", ephemeral=True); return
        e = lolka.Embed(title="📝 Заявка", color=lolka.Color.orange())
        e.add_field(name="Пользователь", value=interaction.user.mention, inline=False)
        e.add_field(name="Имя", value=self.name.value, inline=True)
        e.add_field(name="Возраст", value=self.age.value, inline=True)
        e.add_field(name="Причина", value=self.reason.value, inline=False)
        await ch.send(embed=e, view=ApplicationReviewView(interaction.user.id))
        await interaction.response.send_message("✅ Отправлено!", ephemeral=True)

class ApplicationReviewView(ui.View):
    def __init__(self, aid):
        super().__init__(timeout=None); self.aid = aid
    def _is_mod(self, i): return i.user == i.guild.owner or any(r.name in SUPPORT_ROLE_NAMES for r in i.user.roles)

    @ui.button(label="Одобрить", style=lolka.ButtonStyle.success, emoji="✅")
    async def approve(self, interaction, button):
        if not self._is_mod(interaction):
            await interaction.response.send_message("❌ Только модераторы.", ephemeral=True); return
        embed = interaction.message.embeds[0]; embed.color = lolka.Color.green()
        embed.add_field(name="Статус", value=f"✅ {interaction.user.mention}", inline=False)
        await interaction.message.edit(embed=embed, view=None)
        await interaction.response.send_message("✅ Одобрено.", ephemeral=True)

    @ui.button(label="Отклонить", style=lolka.ButtonStyle.danger, emoji="❌")
    async def reject(self, interaction, button):
        if not self._is_mod(interaction):
            await interaction.response.send_message("❌ Только модераторы.", ephemeral=True); return
        embed = interaction.message.embeds[0]; embed.color = lolka.Color.red()
        embed.add_field(name="Статус", value=f"❌ {interaction.user.mention}", inline=False)
        await interaction.message.edit(embed=embed, view=None)
        await interaction.response.send_message("❌ Отклонено.", ephemeral=True)

class ApplicationPanelView(ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @ui.button(label="Подать заявку", style=lolka.ButtonStyle.primary, emoji="📝", custom_id="apply_button")
    async def apply(self, interaction, button):
        await interaction.response.send_modal(ApplicationModal())

# ==================== КОМАНДЫ ====================
@bot.tree.command(name="помощь", description="Список команд")
async def help_cmd(interaction: lolka.Interaction) -> None:
    e = lolka.Embed(title="🤖 Команды", color=lolka.Color.blue())
    for c in ["/бан", "/мут", "/разбан", "/размут", "/темпбан", "/темпроль", "/роль", "/роль-меню",
              "/цвет-роли", "/уведомления-роли", "/хобби-роли", "/заявка-роль-панель", "/тикет-панель",
              "/заявка-панель", "/репорт-панель", "/верификация-панель", "/варн", "/варны", "/снять-варны",
              "/варн-снять", "/варны-все", "/очистить", "/слоумод", "/лок", "/анлок", "/розыгрыш", "/опрос",
              "/ивент", "/профиль", "/топ", "/статистика", "/сервер-статистика", "/баланс", "/перевести",
              "/ежедневно", "/магазин", "/рулетка", "/слоты", "/монетка", "/бл-добавить", "/бл-удалить",
              "/бл-список", "/бан-масс", "/мут-масс", "/шаблон-создать", "/наказать"]:
        e.add_field(name=c, value="—", inline=False)
    await interaction.response.send_message(embed=e, ephemeral=True)

# --- Модерация ---
@bot.tree.command(name="бан", description="Забанить")
@app_commands.describe(member="Участник", reason="Причина")
@app_commands.checks.has_permissions(ban_members=True)
async def ban_cmd(interaction: lolka.Interaction, member: lolka.Member, reason: str = "Не указана") -> None:
    await interaction.response.defer()
    try:
        await member.ban(reason=reason)
        track_mod(interaction.guild.id, interaction.user.id, "ban")
        await interaction.followup.send(f"✅ {member.mention} забанен.")
        await log_action(interaction.guild, "🔨 Бан", f"{member.mention}", lolka.Color.dark_red(), {"Модератор": interaction.user.mention, "Причина": reason})
    except lolka.Forbidden:
        await interaction.followup.send("❌ Нет прав.")

@bot.tree.command(name="мут", description="Мут")
@app_commands.describe(member="Участник", minutes="Минуты", reason="Причина")
@has_allowed_role()
async def mute_cmd(interaction: lolka.Interaction, member: lolka.Member, minutes: int, reason: str = "Не указана") -> None:
    await interaction.response.defer()
    if minutes > 40320:
        await interaction.followup.send("❌ Максимум 28 дней."); return
    await member.timeout(timedelta(minutes=minutes), reason=reason)
    track_mod(interaction.guild.id, interaction.user.id, "mute")
    await interaction.followup.send(f"✅ Мут {minutes} мин.")
    await log_action(interaction.guild, "🔇 Мут", f"{member.mention}", lolka.Color.dark_orange(), {"Модератор": interaction.user.mention, "Длительность": f"{minutes} мин"})

@bot.tree.command(name="разбан", description="Разбанить")
@app_commands.describe(user_id="ID", reason="Причина")
@app_commands.checks.has_permissions(ban_members=True)
async def unban_cmd(interaction: lolka.Interaction, user_id: str, reason: str = "Не указана") -> None:
    await interaction.response.defer()
    try:
        user = await bot.fetch_user(int(user_id))
        await interaction.guild.unban(user, reason=reason)
        await interaction.followup.send(f"✅ {user.mention} разбанен.")
    except ValueError: await interaction.followup.send("❌ Неверный ID.")
    except lolka.NotFound: await interaction.followup.send("❌ Не в бане.")
    except lolka.HTTPException: await interaction.followup.send("❌ Ошибка Discord.")

@bot.tree.command(name="размут", description="Снять мут")
@app_commands.describe(member="Участник", reason="Причина")
@has_allowed_role()
async def unmute_cmd(interaction: lolka.Interaction, member: lolka.Member, reason: str = "Не указана") -> None:
    await interaction.response.defer()
    await member.timeout(None, reason=reason)
    await interaction.followup.send("✅ Снят мут.")

@bot.tree.command(name="темпбан", description="Временный бан")
@app_commands.describe(member="Участник", minutes="Минуты", reason="Причина")
@has_allowed_role()
async def tempban_cmd(interaction: lolka.Interaction, member: lolka.Member, minutes: int, reason: str = "Не указана") -> None:
    await interaction.response.defer()
    await member.ban(reason=f"[TEMP] {reason}")
    until = int((datetime.utcnow() + timedelta(minutes=minutes)).timestamp())
    temp_punishments.append({"type": "ban", "user": member.id, "guild": interaction.guild.id, "until": until})
    save_json(TEMP_FILE, temp_punishments)
    await interaction.followup.send(f"✅ Темп-бан на {minutes} мин.")

@bot.tree.command(name="темпроль", description="Временная роль")
@app_commands.describe(member="Участник", role="Роль", minutes="Минуты")
@has_allowed_role()
async def temprole_cmd(interaction: lolka.Interaction, member: lolka.Member, role: lolka.Role, minutes: int) -> None:
    await interaction.response.defer()
    await member.add_roles(role, reason="Временная роль")
    until = int((datetime.utcnow() + timedelta(minutes=minutes)).timestamp())
    temp_punishments.append({"type": "role", "user": member.id, "role": role.id, "guild": interaction.guild.id, "until": until})
    save_json(TEMP_FILE, temp_punishments)
    await interaction.followup.send(f"✅ Роль {role.mention} на {minutes} мин.")

@bot.tree.command(name="роль", description="Выдать роль")
@app_commands.describe(member="Участник", role="Роль")
@has_allowed_role()
async def role_cmd(interaction: lolka.Interaction, member: lolka.Member, role: lolka.Role) -> None:
    await interaction.response.defer()
    if role >= interaction.guild.me.top_role:
        await interaction.followup.send("❌ Роль выше бота."); return
    await member.add_roles(role, reason=f"Выдал {interaction.user}")
    await interaction.followup.send("✅ Роль выдана.")

@bot.tree.command(name="роль-меню", description="Меню ролей")
@has_allowed_role()
async def role_menu_cmd(interaction: lolka.Interaction) -> None:
    await interaction.channel.send(embed=lolka.Embed(title="🎭 Роли", description="Выберите роль.", color=lolka.Color.purple()), view=RoleSelectView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="цвет-роли", description="Цветные роли")
@has_allowed_role()
async def color_roles_cmd(interaction: lolka.Interaction) -> None:
    await interaction.channel.send(embed=lolka.Embed(title="🎨 Цветные роли", color=lolka.Color.blue()), view=ColorRoleView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="уведомления-роли", description="Роли уведомлений")
@has_allowed_role()
async def notify_roles_cmd(interaction: lolka.Interaction) -> None:
    await interaction.channel.send(embed=lolka.Embed(title="🔔 Уведомления", color=lolka.Color.gold()), view=NotifyRoleView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="хобби-роли", description="Хобби-роли")
@has_allowed_role()
async def hobby_roles_cmd(interaction: lolka.Interaction) -> None:
    await interaction.channel.send(embed=lolka.Embed(title="🎮 Хобби", color=lolka.Color.green()), view=HobbyRoleView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="заявка-роль-панель", description="Заявки на роль")
@has_allowed_role()
async def role_application_panel_cmd(interaction: lolka.Interaction) -> None:
    await interaction.channel.send(embed=lolka.Embed(title="📝 Заявка на роль", color=lolka.Color.blurple()), view=RoleApplicationPanelView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="тикет-панель", description="Тикеты")
@has_allowed_role()
async def ticket_panel_cmd(interaction: lolka.Interaction) -> None:
    await interaction.channel.send(embed=lolka.Embed(title="📩 Поддержка", color=lolka.Color.blue()), view=TicketPanelView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="заявка-панель", description="Заявки")
@has_allowed_role()
async def application_panel_cmd(interaction: lolka.Interaction) -> None:
    await interaction.channel.send(embed=lolka.Embed(title="📝 Заявка", color=lolka.Color.orange()), view=ApplicationPanelView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="репорт-панель", description="Репорты")
@has_allowed_role()
async def report_panel_cmd(interaction: lolka.Interaction) -> None:
    await interaction.channel.send(embed=lolka.Embed(title="🚨 Репорты", color=lolka.Color.red()), view=ReportPanelView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="верификация-панель", description="Верификация")
@has_allowed_role()
async def verify_panel_cmd(interaction: lolka.Interaction) -> None:
    await interaction.channel.send(embed=lolka.Embed(title="✅ Верификация", description="Нажмите кнопку ниже.", color=lolka.Color.green()), view=VerifyView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="варн", description="Варн")
@app_commands.describe(member="Участник", reason="Причина")
@has_allowed_role()
async def warn_cmd(interaction: lolka.Interaction, member: lolka.Member, reason: str = "Не указана") -> None:
    c = add_warn(interaction.guild.id, member.id, interaction.user.id, reason)
    track_mod(interaction.guild.id, interaction.user.id, "warn")
    await interaction.response.send_message(f"⚠️ {member.mention} получил варн ({c}).")
    if c == config.get("warn_mute_threshold", 3):
        try:
            await member.timeout(timedelta(minutes=config.get("warn_mute_minutes", 60)), reason=f"Автонаказание: {c} варнов")
            await interaction.channel.send(f"🔇 {member.mention} замучен за {c} варнов.")
        except lolka.Forbidden: pass
    elif c >= config.get("warn_ban_threshold", 5):
        try:
            await member.ban(reason=f"Автонаказание: {c} варнов")
            await interaction.channel.send(f"🔨 {member.mention} забанен за {c} варнов.")
        except lolka.Forbidden: pass

@bot.tree.command(name="варны", description="Варны")
@app_commands.describe(member="Участник")
@has_allowed_role()
async def warns_cmd(interaction: lolka.Interaction, member: lolka.Member) -> None:
    ws = get_warns(interaction.guild.id, member.id)
    if not ws:
        await interaction.response.send_message("✅ Нет варнов.", ephemeral=True); return
    e = lolka.Embed(title=f"Варны {member}", color=lolka.Color.yellow())
    for i, w in enumerate(ws, 1):
        e.add_field(name=f"#{i}", value=f"{w['reason']} ({w['timestamp'][:10]})", inline=False)
    await interaction.response.send_message(embed=e, ephemeral=True)

@bot.tree.command(name="снять-варны", description="Снять все варны")
@app_commands.describe(member="Участник")
@has_allowed_role()
async def clear_warns_cmd(interaction: lolka.Interaction, member: lolka.Member) -> None:
    c = clear_warns(interaction.guild.id, member.id)
    await interaction.response.send_message(f"✅ Снято {c}.")

@bot.tree.command(name="варн-снять", description="Снять конкретный варн по номеру")
@app_commands.describe(member="Участник", index="Номер варна (с 1)")
@has_allowed_role()
async def remove_warn_cmd(interaction: lolka.Interaction, member: lolka.Member, index: int) -> None:
    if remove_warn(interaction.guild.id, member.id, index - 1):
        await interaction.response.send_message(f"✅ Варн #{index} снят.")
    else:
        await interaction.response.send_message("❌ Варн не найден.", ephemeral=True)

@bot.tree.command(name="варны-все", description="Все варны на сервере")
@has_allowed_role()
async def all_warns_cmd(interaction: lolka.Interaction) -> None:
    e = lolka.Embed(title="📋 Все варны", color=lolka.Color.yellow())
    count = 0
    for k, lst in warns.items():
        if not k.startswith(f"{interaction.guild.id}:"): continue
        uid = k.split(":")[1]
        e.add_field(name=f"<@{uid}> — {len(lst)}", value="; ".join(w["reason"][:40] for w in lst[:3]) or "—", inline=False)
        count += 1
        if count >= 20: break
    await interaction.response.send_message(embed=e, ephemeral=True)

@bot.tree.command(name="очистить", description="Очистить")
@app_commands.describe(amount="1-100")
@has_allowed_role()
async def clear_cmd(interaction: lolka.Interaction, amount: int) -> None:
    if not 1 <= amount <= 100:
        await interaction.response.send_message("❌ 1-100.", ephemeral=True); return
    await interaction.response.defer(ephemeral=True)
    d = await interaction.channel.purge(limit=amount)
    track_mod(interaction.guild.id, interaction.user.id, "clear")
    await interaction.followup.send(f"✅ Удалено {len(d)}.", ephemeral=True)

@bot.tree.command(name="слоумод", description="Слоу-мод")
@app_commands.describe(seconds="Секунды")
@has_allowed_role()
async def slowmode_cmd(interaction: lolka.Interaction, seconds: int) -> None:
    await interaction.channel.edit(slowmode_delay=seconds)
    await interaction.response.send_message(f"✅ {seconds} сек.")

@bot.tree.command(name="лок", description="Лок")
@has_allowed_role()
async def lock_cmd(interaction: lolka.Interaction) -> None:
    ow = interaction.channel.overwrites_for(interaction.guild.default_role); ow.send_messages = False
    await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=ow)
    await interaction.response.send_message("🔒 Заблокирован.")

@bot.tree.command(name="анлок", description="Анлок")
@has_allowed_role()
async def unlock_cmd(interaction: lolka.Interaction) -> None:
    ow = interaction.channel.overwrites_for(interaction.guild.default_role); ow.send_messages = None
    await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=ow)
    await interaction.response.send_message("🔓 Разблокирован.")

@bot.tree.command(name="бан-масс", description="Массовый бан")
@app_commands.describe(ids="ID через запятую", reason="Причина")
@has_allowed_role()
async def massban_cmd(interaction: lolka.Interaction, ids: str, reason: str = "Массовый бан") -> None:
    try:
        uid_list = [int(x.strip()) for x in ids.split(",") if x.strip().isdigit()]
    except ValueError:
        await interaction.response.send_message("❌ Неверный формат.", ephemeral=True); return
    if not uid_list:
        await interaction.response.send_message("❌ Пустой список.", ephemeral=True); return
    await interaction.response.send_message(f"⚠️ Забанить {len(uid_list)} человек? Подтвердите.", view=MassBanConfirmView(uid_list, reason), ephemeral=True)

@bot.tree.command(name="мут-масс", description="Массовый мут")
@app_commands.describe(ids="ID через запятую", minutes="Минуты")
@has_allowed_role()
async def massmute_cmd(interaction: lolka.Interaction, ids: str, minutes: int) -> None:
    await interaction.response.defer()
    ok = 0
    for x in ids.split(","):
        x = x.strip()
        if not x.isdigit(): continue
        m = interaction.guild.get_member(int(x))
        if m:
            try:
                await m.timeout(timedelta(minutes=minutes), reason="Массовый мут")
                ok += 1
            except lolka.Forbidden: pass
    await interaction.followup.send(f"✅ Замучено {ok}.")

@bot.tree.command(name="шаблон-создать", description="Создать шаблон наказания")
@app_commands.describe(name="Название", action="ban/mute", minutes="Минуты (для mute)", reason="Причина")
@has_allowed_role()
async def template_create_cmd(interaction: lolka.Interaction, name: str, action: str, minutes: int = 0, reason: str = "Нарушение") -> None:
    if action not in ("ban", "mute"):
        await interaction.response.send_message("❌ action: ban или mute.", ephemeral=True); return
    templates[name] = {"action": action, "minutes": minutes, "reason": reason}
    save_json(TEMPLATES_FILE, templates)
    await interaction.response.send_message(f"✅ Шаблон **{name}** создан.")

@bot.tree.command(name="наказать", description="Наказать по шаблону")
@app_commands.describe(member="Участник", template="Название шаблона")
@has_allowed_role()
async def punish_cmd(interaction: lolka.Interaction, member: lolka.Member, template: str) -> None:
    t = templates.get(template)
    if not t:
        await interaction.response.send_message("❌ Шаблон не найден.", ephemeral=True); return
    try:
        if t["action"] == "ban":
            await member.ban(reason=t["reason"])
        elif t["action"] == "mute":
            await member.timeout(timedelta(minutes=t["minutes"]), reason=t["reason"])
        await interaction.response.send_message(f"✅ {member.mention} наказан по шаблону **{template}**.")
    except lolka.Forbidden:
        await interaction.response.send_message("❌ Нет прав.", ephemeral=True)

# --- Чёрный список ---
@bot.tree.command(name="бл-добавить", description="Добавить слово в чёрный список")
@app_commands.describe(word="Слово")
@has_allowed_role()
async def bl_add_cmd(interaction: lolka.Interaction, word: str) -> None:
    if word.lower() in blacklist:
        await interaction.response.send_message("❌ Уже есть.", ephemeral=True); return
    blacklist.append(word.lower())
    save_json(BLACKLIST_FILE, blacklist)
    await interaction.response.send_message(f"✅ `{word}` добавлено.")

@bot.tree.command(name="бл-удалить", description="Удалить слово из чёрного списка")
@app_commands.describe(word="Слово")
@has_allowed_role()
async def bl_del_cmd(interaction: lolka.Interaction, word: str) -> None:
    if word.lower() in blacklist:
        blacklist.remove(word.lower())
        save_json(BLACKLIST_FILE, blacklist)
        await interaction.response.send_message(f"✅ `{word}` удалено.")
    else:
        await interaction.response.send_message("❌ Нет такого.", ephemeral=True)

@bot.tree.command(name="бл-список", description="Показать чёрный список")
@has_allowed_role()
async def bl_list_cmd(interaction: lolka.Interaction) -> None:
    if not blacklist:
        await interaction.response.send_message("✅ Список пуст.", ephemeral=True); return
    e = lolka.Embed(title="🚫 Чёрный список", description="\n".join(blacklist[:50]), color=lolka.Color.dark_red())
    await interaction.response.send_message(embed=e, ephemeral=True)

# --- Экономика ---
@bot.tree.command(name="баланс", description="Баланс монет")
@app_commands.describe(member="Участник")
async def balance_cmd(interaction: lolka.Interaction, member: lolka.Member = None) -> None:
    m = member or interaction.user
    coins = get_coins(interaction.guild.id, m.id)
    e = lolka.Embed(title=f"💰 Баланс {m}", description=f"**{coins}** монет", color=lolka.Color.gold())
    await interaction.response.send_message(embed=e)

@bot.tree.command(name="перевести", description="Перевести монеты")
@app_commands.describe(member="Кому", amount="Сколько")
async def transfer_cmd(interaction: lolka.Interaction, member: lolka.Member, amount: int) -> None:
    if amount <= 0:
        await interaction.response.send_message("❌ >0.", ephemeral=True); return
    if member == interaction.user:
        await interaction.response.send_message("❌ Себе нельзя.", ephemeral=True); return
    if get_coins(interaction.guild.id, interaction.user.id) < amount:
        await interaction.response.send_message("❌ Не хватает.", ephemeral=True); return
    add_coins(interaction.guild.id, interaction.user.id, -amount)
    add_coins(interaction.guild.id, member.id, amount)
    await interaction.response.send_message(f"✅ Переведено **{amount}** монет {member.mention}.")

@bot.tree.command(name="ежедневно", description="Ежедневная награда")
async def daily_cmd(interaction: lolka.Interaction) -> None:
    key = f"{interaction.guild.id}:{interaction.user.id}"
    data = economy.setdefault(key, {"coins": 0, "last_daily": 0, "streak": 0})
    now = int(datetime.utcnow().timestamp())
    if now - data.get("last_daily", 0) < 86400:
        wait = 86400 - (now - data["last_daily"])
        await interaction.response.send_message(f"⏳ Следующая награда через {wait // 3600} ч.", ephemeral=True); return
    if now - data.get("last_daily", 0) < 172800:
        data["streak"] = data.get("streak", 0) + 1
    else:
        data["streak"] = 1
    reward = 50 + data["streak"] * 10
    data["coins"] += reward
    data["last_daily"] = now
    save_json(ECONOMY_FILE, economy)
    await interaction.response.send_message(f"💰 Награда: **{reward}** монет. Стрик: {data['streak']} дней.")

@bot.tree.command(name="магазин", description="Магазин")
async def shop_cmd(interaction: lolka.Interaction) -> None:
    e = lolka.Embed(title="🛒 Магазин", color=lolka.Color.gold())
    for name, v in SHOP_ITEMS.items():
        e.add_field(name=name, value=f"{v['price']} монет — {v['desc']}", inline=False)
    await interaction.channel.send(embed=e, view=ShopView())
    await interaction.response.send_message("✅ Отправлено.", ephemeral=True)

@bot.tree.command(name="рулетка", description="Рулетка")
@app_commands.describe(bet="Ставка")
async def roulette_cmd(interaction: lolka.Interaction, bet: int) -> None:
    if bet <= 0 or get_coins(interaction.guild.id, interaction.user.id) < bet:
        await interaction.response.send_message("❌ Не хватает или ставка ≤ 0.", ephemeral=True); return
    win = random.random() < 0.48
    if win:
        add_coins(interaction.guild.id, interaction.user.id, bet)
        await interaction.response.send_message(f"🎉 Победа! +{bet} монет.")
    else:
        add_coins(interaction.guild.id, interaction.user.id, -bet)
        await interaction.response.send_message(f"😢 Проигрыш. -{bet} монет.")

@bot.tree.command(name="слоты", description="Слоты")
@app_commands.describe(bet="Ставка")
async def slots_cmd(interaction: lolka.Interaction, bet: int) -> None:
    if bet <= 0 or get_coins(interaction.guild.id, interaction.user.id) < bet:
        await interaction.response.send_message("❌ Не хватает.", ephemeral=True); return
    symbols = ["🍒", "🍋", "🍊", "💎", "7️⃣"]
    result = [random.choice(symbols) for _ in range(3)]
    if result[0] == result[1] == result[2]:
        add_coins(interaction.guild.id, interaction.user.id, bet * 5)
        await interaction.response.send_message(f"{' '.join(result)} — Джекпот! +{bet*5} монет.")
    elif len(set(result)) == 2:
        add_coins(interaction.guild.id, interaction.user.id, bet * 2)
        await interaction.response.send_message(f"{' '.join(result)} — Победа! +{bet*2} монет.")
    else:
        add_coins(interaction.guild.id, interaction.user.id, -bet)
        await interaction.response.send_message(f"{' '.join(result)} — Проигрыш. -{bet} монет.")

@bot.tree.command(name="монетка", description="Монетка")
@app_commands.describe(bet="Ставка", side="орёл/решка")
async def coin_cmd(interaction: lolka.Interaction, bet: int, side: str) -> None:
    if bet <= 0 or get_coins(interaction.guild.id, interaction.user.id) < bet:
        await interaction.response.send_message("❌ Не хватает.", ephemeral=True); return
    if side.lower() not in ("орёл", "решка"):
        await interaction.response.send_message("❌ орёл или решка.", ephemeral=True); return
    res = random.choice(["орёл", "решка"])
    if res == side.lower():
        add_coins(interaction.guild.id, interaction.user.id, bet)
        await interaction.response.send_message(f"🪙 {res} — победа! +{bet}.")
    else:
        add_coins(interaction.guild.id, interaction.user.id, -bet)
        await interaction.response.send_message(f"🪙 {res} — проигрыш. -{bet}.")

# --- Профиль / статистика ---
@bot.tree.command(name="профиль", description="Профиль")
@app_commands.describe(member="Участник")
async def profile_cmd(interaction: lolka.Interaction, member: lolka.Member = None) -> None:
    m = member or interaction.user
    d = levels.get(f"{interaction.guild.id}:{m.id}", {"xp": 0, "level": 1})
    coins = get_coins(interaction.guild.id, m.id)
    ach = achievements.get(f"{interaction.guild.id}:{m.id}", [])
    e = lolka.Embed(title=f"Профиль {m}", color=lolka.Color.blurple())
    e.add_field(name="Уровень", value=str(d["level"]), inline=True)
    e.add_field(name="XP", value=f"{d['xp']}/{xp_for_level(d['level'])}", inline=True)
    e.add_field(name="Монеты", value=str(coins), inline=True)
    e.add_field(name="Достижения", value=", ".join(ach) if ach else "—", inline=False)
    await interaction.response.send_message(embed=e)

@bot.tree.command(name="топ", description="Топ по уровню")
async def top_cmd(interaction: lolka.Interaction) -> None:
    items = [(k, v) for k, v in levels.items() if k.startswith(f"{interaction.guild.id}:")]
    items.sort(key=lambda x: (x[1]["level"], x[1]["xp"]), reverse=True)
    e = lolka.Embed(title="🏆 Топ", color=lolka.Color.gold())
    for i, (k, v) in enumerate(items[:10], 1):
        uid = k.split(":")[1]
        e.add_field(name=f"#{i}", value=f"<@{uid}> — ур. {v['level']} ({v['xp']} XP)", inline=False)
    await interaction.response.send_message(embed=e)

@bot.tree.command(name="статистика", description="Статистика модерации")
@has_allowed_role()
async def stats_cmd(interaction: lolka.Interaction) -> None:
    e = lolka.Embed(title="📊 Статистика модерации", color=lolka.Color.blue())
    for k, v in mod_stats.items():
        if not k.startswith(f"{interaction.guild.id}:"): continue
        uid = k.split(":")[1]
        e.add_field(name=f"<@{uid}>", value=f"Баны: {v.get('ban',0)} | Мюты: {v.get('mute',0)} | Варны: {v.get('warn',0)} | Очистки: {v.get('clear',0)}", inline=False)
    await interaction.response.send_message(embed=e, ephemeral=True)

@bot.tree.command(name="сервер-статистика", description="Статистика сервера за неделю")
@has_allowed_role()
async def server_stats_cmd(interaction: lolka.Interaction) -> None:
    e = lolka.Embed(title="📈 Статистика сервера (7 дней)", color=lolka.Color.blue())
    days = sorted([k for k in daily_stats if k.startswith(f"{interaction.guild.id}:")])[-7:]
    for dk in days:
        v = daily_stats[dk]
        day = dk.split(":")[1]
        e.add_field(name=day, value=f"💬 {v.get('messages',0)} | 📥 {v.get('joins',0)} | 📤 {v.get('leaves',0)}", inline=False)
    await interaction.response.send_message(embed=e, ephemeral=True)

@bot.tree.command(name="розыгрыш", description="Розыгрыш")
@app_commands.describe(prize="Приз", duration="Минуты")
@has_allowed_role()
async def giveaway_cmd(interaction: lolka.Interaction, prize: str, duration: int) -> None:
    end = datetime.utcnow() + timedelta(minutes=duration)
    e = lolka.Embed(title="🎉 Розыгрыш!", description=f"**{prize}**\n<t:{int(end.timestamp())}:R>", color=lolka.Color.gold())
    msg = await interaction.channel.send(embed=e, view=GiveawayView())
    bot.giveaway_participants[msg.id] = set()
    await interaction.response.send_message("✅ Запущен.", ephemeral=True)
    await asyncio.sleep(duration * 60)
    parts = bot.giveaway_participants.get(msg.id, set())
    if not parts:
        await msg.edit(embed=lolka.Embed(title="🎉 Окончен", description="Нет участников.", color=lolka.Color.red()), view=None); return
    w = random.choice(list(parts))
    await msg.edit(embed=lolka.Embed(title="🎉 Окончен", description=f"Победитель: <@{w}>", color=lolka.Color.green()), view=None)

@bot.tree.command(name="опрос", description="Опрос")
@app_commands.describe(question="Вопрос")
@has_allowed_role()
async def poll_cmd(interaction: lolka.Interaction, question: str) -> None:
    e = lolka.Embed(title="📊 Опрос", description=question, color=lolka.Color.blue())
    e.add_field(name="👍 Да", value="0", inline=True); e.add_field(name="👎 Нет", value="0", inline=True)
    msg = await interaction.channel.send(embed=e, view=PollView())
    bot.poll_votes[msg.id] = {"yes": set(), "no": set()}
    await interaction.response.send_message("✅ Создан.", ephemeral=True)

@bot.tree.command(name="ивент", description="Создать ивент")
@app_commands.describe(name="Название", minutes="Через сколько минут")
@has_allowed_role()
async def event_cmd(interaction: lolka.Interaction, name: str, minutes: int) -> None:
    start = datetime.utcnow() + timedelta(minutes=minutes)
    try:
        ev = await interaction.guild.create_scheduled_event(name=name, start_time=start, entity_type=lolka.EntityType.voice, channel=interaction.user.voice.channel if interaction.user.voice else None)
        events_data[str(ev.id)] = {"name": name, "time": start.isoformat(), "guild": interaction.guild.id, "channel": interaction.channel.id, "reminded": False}
        save_json(EVENTS_FILE, events_data)
        await interaction.response.send_message(f"✅ Ивент **{name}** на {start.strftime('%d.%m %H:%M')}.")
    except Exception as e:
        await interaction.response.send_message(f"❌ {e}", ephemeral=True)

# ==================== ОШИБКИ ====================
@bot.tree.error
async def on_app_command_error(interaction: lolka.Interaction, error: app_commands.AppCommandError) -> None:
    if interaction.response.is_done():
        send = lambda m: interaction.followup.send(m, ephemeral=True)
    else:
        send = lambda m: interaction.response.send_message(m, ephemeral=True)
    if isinstance(error, app_commands.MissingPermissions):
        await send("❌ Нет прав.")
    elif isinstance(error, app_commands.CheckFailure):
        await send("❌ Только Администратор / Модератор Сервера.")
    else:
        await send(f"❌ Ошибка: {error}")

# ==================== ЗАПУСК ====================
bot.run("MTAwMDQwNTk3OTAyMzM2MQ.ssc7ahTXEivNE0EIy_fJ-oaINF_u5cdsAK-s9EzD8jU")