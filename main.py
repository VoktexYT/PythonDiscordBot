import discord
from discord.ext import commands
import json


bot = commands.Bot(command_prefix='!')
log = {}

@bot.event
async def on_message(message):
    if message.author != bot.user:
        if message.author in log:
            log[message.author] += 1
        else:
            log[message.author] = 0

@bot.event
async def on_ready():
    print('Go !')


@bot.command()
async def level(ctx: discord.ext.commands.context.Context):
    await ctx.reply('Hi !!')


@commands.has_role('Admin')
@bot.command()
async def ban(ctx: discord.ext.commands.context.Context, member: discord.Member, *, reason=None):
    await member.ban(reason=reason)
    await ctx.reply(member.display_name + ' is banned')


@commands.has_role('Admin')
@bot.command()
async def kick(ctx: discord.ext.commands.context.Context, member: discord.Member, *, reason=None):
    await member.kick(reason=reason)
    await ctx.reply(member.display_name + ' is kicked')


@commands.has_role('Admin')
@commands.has_role('🏆 -- VIP -- 🏆')
@bot.command()
async def nickname(ctx: discord.ext.commands.context.Context, member: discord.Member, name):
    await member.edit(nick=name)


@bot.command()
async def rule(ctx):
    embed = discord.Embed(name=ctx.author.display_name, title='-- RULES --', color=0xFFFFFF)
    await ctx.send(embed=embed)

bot.run('<TOCKEN>')
