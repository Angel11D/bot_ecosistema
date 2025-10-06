# This example requires the 'members' and 'message_content' privileged intents to function.
import os
import discord
from discord.ext import commands
import random

description = """An example bot to showcase the discord.ext.commands extension
module.

There are a number of utility commands being showcased here."""

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='?', description=description, intents=intents)

@bot.event
async def on_ready():
    # Tell the type checker that User is filled up at this point
    assert bot.user is not None

    print(f'Logged in as {bot.user} (ID: {bot.user.id})')
    print('------')


@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)


@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)

@bot.command()
async def mem(ctx):
    image = random.choice(os.listdir("images"))
    with open(f'images/{image}', 'rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
        # A continuación, podemos enviar este archivo como parámetro.
        await ctx.send(file=picture)

@bot.command(description='For when you wanna settle the score some other way')
async def choose(ctx, *choices: str):
    """Chooses between multiple choices."""
    await ctx.send(random.choice(choices))


@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)


@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    # Joined at can be None in very bizarre cases so just handle that as well
    if member.joined_at is None:
        await ctx.send(f'{member} has no join date.')
    else:
        await ctx.send(f'{member} joined {discord.utils.format_dt(member.joined_at)}')


@bot.group()
async def cool(ctx):
    """Says if a user is cool.

    In reality this just checks if a subcommand is being invoked.
    """
    if ctx.invoked_subcommand is None:
        await ctx.send(f'No, {ctx.subcommand_passed} is not cool')


@cool.command(name='bot')
async def _bot(ctx):
    """Is the bot cool?"""
    await ctx.send('Yes, the bot is cool.')

@bot.command(name='reciclar')
async def recycling_info(ctx, choice: str="reciclar"):
    """
    Muestra qué objetos SÍ o NO se deben reciclar.
    Uso: !reciclar si   |   !reciclar no
    """
    RECICLABLES_SI = [
        "✅ Botellas de Plástico (Amarillo): Vacías y aplastadas.",
        "✅ Latas de Refresco o Cerveza (Amarillo): Vacías y aplastadas.",
        "✅ Periódicos y Revistas (Azul): Limpios y sin grapas.",
        "✅ Frascos de Vidrio (Verde): Lavados y sin tapa.",
        "✅ Cartón (Azul): Aplanado y sin cinta adhesiva."
    ]

    RECICLABLES_NO = [
        "❌ Cerámica o Porcelana (NO es vidrio reciclable).",
        "❌ Papel sucio o mojado (Ej. servilletas usadas).",
        "❌ Espejos y Bombillas (Requieren punto limpio, no contenedor verde).",
        "❌ Juguetes de plástico y electrónicos (Punto limpio).",
        "❌ Pañales y toallitas húmedas (Contenedor de basura normal)."
    ]
    if choice == 'reciclar':
        await ctx.send("Por favor, usa `?reciclar si` o `?reciclar no` para ver los objetos reciclables o no reciclables.")
    elif choice == 'si':
        titulo = "Objetos que si puedes reciclar:"
        lista_final = "\n".join(RECICLABLES_SI)
        await ctx.send(f"{titulo}\n{lista_final}")
    elif choice == 'no':
        titulo = "Objetos que no se puede reciclar:"
        lista_final = "\n".join(RECICLABLES_NO)
        await ctx.send(f"{titulo}\n{lista_final}")
    else:
        await ctx.send("Por favor, elige 'si' o 'no' como opción.")

bot.run('Token')
