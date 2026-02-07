import discord
from discord.ext import commands
from config import DATABASE,TOKEN
import logic

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="/", intents=intents)

db = logic.DB_Manager(DATABASE)

@bot.event
async def on_ready():
    print(f"{bot.user} çalışıyor")

@bot.command()
async def dev(ctx, *, developer):
    games = db.games_by_dev(developer)
    if not games:
        await ctx.send("Oyun bulunamadı")
        return
    await ctx.send("\n".join(g[0] for g in games))

@bot.command()
async def genre(ctx, *, genre):
    games = db.games_by_genre(genre)
    await ctx.send("\n".join(g[0] for g in games) or "Yok")

@bot.command()
async def highrate(ctx):
    games = db.games_above_8()
    await ctx.send("\n".join(f"{g[0]} ({g[1]})" for g in games))

@bot.command()
async def platform(ctx, *, platform):
    games = db.games_by_platform(platform)
    if not games:
        await ctx.send("Bu platformda oyun yok")
        return

    await ctx.send("\n".join(g[0] for g in games))
    
@bot.command()
async def count(ctx, category, *, value):
    if category != "genre":
        await ctx.send("Sadece genre sayılabilir")
        return

    total = db.count_by_genre(value)
    await ctx.send(f"{value} türünde {total} oyun var")

@bot.command()
async def recommend(ctx, *, genre):
    game = db.recommend_by_genre(genre)
    if not game:
        await ctx.send("Oyun bulunamadı")
        return

    await ctx.send(f"Sana şunu öneriyorum:  **{game[0][0]}**")

@bot.command()
async def pub(ctx, *, publisher):
    games = db.games_by_publisher(publisher)
    await ctx.send("\n".join(g[0] for g in games) or "Oyun yok")


@bot.command()
async def randomgame(ctx):
    game = db.random_game()
    await ctx.send(f"🎲 Rastgele oyun: **{game[0][0]}**")


@bot.command()
async def top5(ctx):
    games = db.top_rated()
    await ctx.send("\n".join(f"{g[0]} ⭐ {g[1]}" for g in games))


@bot.command()
async def worst5(ctx):
    games = db.worst_rated()
    await ctx.send("\n".join(f"{g[0]} {g[1]}" for g in games))


@bot.command()
async def pubcount(ctx, *, publisher):
    total = db.publisher_count(publisher)
    await ctx.send(f"{publisher} toplam **{total}** oyun çıkarmış")


@bot.command()
async def pubrandom(ctx, *, publisher):
    game = db.random_by_publisher(publisher)
    await ctx.send(game[0][0] if game else "Bulunamadı")


@bot.command()
async def pubrate(ctx, *, publisher):
    avg = db.avg_rating_by_publisher(publisher)
    await ctx.send(f"{publisher} ortalama puan: **{round(avg,2)}**" if avg else "Veri yok")


@bot.command()
async def bestgenre(ctx, *, genre):
    game = db.best_by_genre(genre)
    await ctx.send(f"{genre} türünün en iyisi: **{game[0][0]} ({game[0][1]})**")


@bot.command()
async def publishers(ctx):
    pubs = db.publisher_list()
    await ctx.send(", ".join(p[0] for p in pubs))


@bot.command()
async def surprise(ctx):
    game = db.select(
        "SELECT title, rating FROM games ORDER BY RANDOM() LIMIT 1"
    )
    await ctx.send(f"🎁 **{game[0][0]}** | ⭐ {game[0][1]}")



bot.run(TOKEN)
