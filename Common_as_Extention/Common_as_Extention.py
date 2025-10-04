import discord
import discord.ext.commands
import typing
import math
import random as rand
from AuxFunctions_For_Bots import *

def setup(bot: discord.ext.commands.Bot):
	ping = bot.ping_dict
	@bot.command(name="wiggle", rest_is_raw=True)
	async def wiggle(ctx, lines: typing.Optional[int] = 16, offset: typing.Optional[int] = 16, *, reptext: str = ""):
		if reptext == "":
			await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `wiggle` command")
			return
		if reptext[0] == " ":
			reptext = reptext[1:]
		s = '\n'.join([' ' * round((offset - offset * math.cos(2*math.pi*i/lines))/2) + reptext for i in range(lines)])
		if len(s) > 2000:
			await reply_normal(ctx, ping, "Length of wiggle is over discord's message length limit (2000 characters)")
			return
		z1, z2 = await send_and_delete(ctx, s, allowed_mentions=discord.AllowedMentions.none())
		if isinstance(z2, BaseException):
			print_error('wiggle → send_and_delete → await msg.delete()', error=z2)

	@bot.command(aliases=["multi-line-wiggle", "multiline-wiggle"])
	async def multilinewiggle(ctx, reptimes: typing.Optional[int], offset: typing.Optional[int] = 16, *rep_text_block):
		if len(rep_text_block) == 0:
			await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `multiline-wiggle` command")
		elif all(map(lambda i: len(i) == 0, rep_text_block)):
			await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `multiline-wiggle` command")
		else:
			reptimes = 16 // len(rep_text_block) if reptimes is None else reptimes
			s = ""
			for i in range(reptimes):
				space_string = " " * round((offset - offset * math.cos(2*math.pi*i/reptimes))/2)
				for individual_block in rep_text_block:
					s += space_string
					s += individual_block
					s += "\n"
			s = s[:-1]
			if len(s) > 2000:
				await reply_normal(ctx, ping, "Length of wiggle is over discord's message length limit (2000 characters)")
				return
			z1, z2 = await send_and_delete(ctx, s, allowed_mentions=discord.AllowedMentions.none())
			if isinstance(z2, BaseException):
				print_error('multiline_wiggle → send_and_delete → await msg.delete()', error=z2)
			
	@bot.command(rest_is_raw=True)
	async def pyramid(ctx, lines: typing.Optional[int] = 5, *, reptext: str = ""):
		if reptext == "":
			await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `wiggle` command")
			return
		if reptext[0] == " ":
			reptext = reptext[1:]
		if "\n" in reptext:
			await reply_normal(ctx, ping, "A `NEWLINE` (aka `\\n`, `linebreak`) character is not allowed in a pyramid as that makes NO sense and it will break the code.")
			return
		if lines <= 0:
			if lines == 0:
				await reply_normal(ctx, ping, "How on earth am i supposed to put zero lines?!")
			else:
				await reply_normal(ctx, ping, "How on earth am i supposed to put a negative number of lines?!")
		else:
			s = ""
			for i in range(1, lines + 1):
				s += reptext * i
				s += "\n"
			for i in range(lines - 1, 0, -1):
				s += reptext * i
				s += "\n"
			if len(s) > 2000:
				await reply_normal(ctx, ping, "Length of the pyramid is over discord's message length limit (2000 characters)")
			else:
				await reply_to_what_person_replies_to(ctx, ping, s, allowed_mentions=discord.AllowedMentions.none())
	@bot.command(aliases=["make-maveshi", "make-person-maveshi"], rest_is_raw=True)
	async def maveshi(ctx, *, person: str = ""):
		if person == "":
			await reply_to_what_person_replies_to(ctx, ping, ctx.author.mention + " is a maveshi.", allowed_mentions=discord.AllowedMentions.none())
		elif person.lower() != " maveshi":
			await reply_to_what_person_replies_to(ctx, ping, person + " is a maveshi.", allowed_mentions=discord.AllowedMentions.none())
		else:
			await reply_to_what_person_replies_to(ctx, ping, person + " is a maveshi.\nwait wha-", allowed_mentions=discord.AllowedMentions.none())
	@bot.command(aliases=["embed-say", "say-embed"], rest_is_raw=True)
	async def say(ctx, *, txt: str = ""):
		if len(txt) == 0:
			await reply_normal(ctx, ping, "Please don't put a blank string... I simply CAN'T say NOTHING.")
		elif txt[0] != " ":
			await reply_normal(ctx, ping, "Invalid Arguments.")
		else:
			s = txt[1:]
			await reply_to_what_person_replies_to(ctx, ping, embed=discord.Embed(description=s, color=discord.Colour.random() if rand.randint(0,1) == 1 else ctx.author.colour).set_author(name=(ctx.author.nick if hasattr(ctx.author, 'nick') and ctx.author.nick is not None else ctx.author.name), icon_url=ctx.author.avatar_url))
	@bot.command(name="..")
	async def __(ctx, size: typing.Optional[int] = 100):
		await reply_to_what_person_replies_to(ctx, ping, "." * size)