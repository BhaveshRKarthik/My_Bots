import discord
import discord.ext.commands
import typing
from AuxFunctions_For_Bots import	(	
										exec_code_69, error_code_69, 
										get_nopunct_str, get_nouni_str, 
										print_new_cmd_line, print_error_cmd_line, 
										print_error, print_perms, 
										getvar, 
										reply_to_what_person_replies_to, reply_normal, send_normal,
										main_base
									)
import BadWordsRegex
from BadWordsRegex import (mod_remove_message, message_mod_check)
import copy
import asyncio
import random as rand

ping = dict(getvar("person-ping.txt", {}))
reactions_map_dict = dict(getvar("highlights-map.txt", {}))
reactions_lock = asyncio.locks.Lock()

bot = discord.ext.commands.Bot(	case_insensitive=True, command_prefix=
								["gm/", "Gm/", "gM/", "GM/", "<@828157673458892872>", "<@!828157673458892872>"], 
								strip_after_prefix=True, intents=discord.Intents(guilds=True, members=True, messages=True, guild_reactions=True), 
								max_messages=10000)
bot.ping_dict = ping
bot.load_extension('Common_as_Extention')

HIGHLIGHTS_WEBHOOKS = {}

@bot.event
async def on_ready():
	wb = await (await bot.fetch_channel(877194316492181505)).webhooks()
	assert len(wb) == 1
	HIGHLIGHTS_WEBHOOKS[846686920108933120] = wb[0]
	wb = await (await bot.fetch_channel(877195789607252018)).webhooks()
	assert len(wb) == 1
	HIGHLIGHTS_WEBHOOKS[0] = wb[0]

async def del_msg(s: str) -> None:
	await (await get_msg(s)).delete()

async def get_msg(s: str) -> discord.Message:
	chid, msgid = s.split('-')
	return await bot.get_channel(int(chid)).fetch_message(int(msgid))

def me() -> discord.User:
	return bot.get_user(720643266542043207)

def general() -> discord.TextChannel:
	return bot.get_channel(803238096094494762)

def nl() -> discord.Guild:
	return bot.get_guild(802619856796516353)

def me_nl() -> discord.Member:
	return bot.get_guild(802619856796516353).get_member(720643266542043207)

@bot.command(name=".")
async def _(ctx, size: typing.Optional[int]=5):
	if 0 < size <= 15:
		await reply_to_what_person_replies_to(ctx, ping, ".\n" * size)
	else:
		print_error_cmd_line(f"{ctx.author.name}, with id {ctx.author.id} tried to put too many `.`'s - {size}")
		
@bot.command(name="ping", aliases=["change-ping", "ping-change", "reply-ping", "ping-reply"])
@discord.ext.commands.dm_only()
async def ping_dm(ctx, is_ping_on: typing.Optional[bool]):
	if is_ping_on is None:
		is_ping_on = not ping.get(ctx.author.id, False)
	ping[ctx.author.id] = is_ping_on
	if is_ping_on:
		await reply_normal(ctx, ping, "Now, the replies will ping you.")
	else:
		await reply_normal(ctx, ping, "Now, the replies will not ping you.")

def add_link_command(link: str, **kwargs):
	@bot.command(**kwargs)
	async def link_command_coro(ctx):
		await reply_to_what_person_replies_to(ctx, ping, embed=discord.Embed().set_image(url=link).set_author(name=(ctx.author.nick if hasattr(ctx.author, 'nick') and ctx.author.nick is not None else ctx.author.name), icon_url=ctx.author.avatar_url))

def add_link_command_permanent(link: str, **kwargs):
	add_link_command(link, **kwargs)
	with open('link-commands.txt', 'a', encoding='utf-8') as f:
		f.write(repr([link, kwargs]))
		f.write('\n')

with open('link-commands.txt', 'r', encoding='utf-8') as f:
	for line in f:
		l = list(eval(line))
		add_link_command(l[0], **l[1])

@bot.command(name="uptime")
async def uptime(ctx):
	await reply_normal(ctx, ping, f"Up since: {startup_dt}\nUp for: {datetime.datetime.now()-startup_dt}")

@bot.command(name="move-me-to")
async def move_me_to(ctx, vc: discord.VoiceChannel):
	await ctx.author.move_to(vc, reason="Move on request.")

@bot.command(name="turn-embed-back-on")
async def embed_backaliser(ctx, message: discord.Message):
	await message.edit(suppress=False)

dies_from_cringe_gifs = ("https://tenor.com/view/shrek-frog-dies-from-cringe-gif-21051437", 
						 "https://tenor.com/view/dies-of-cringe-cringe-gif-20747133", 
						 "https://tenor.com/view/dies-of-cringe-gif-21520777",
						 "https://tenor.com/view/lego-indiana-jones-indy-dies-gif-20900557",
						 "https://tenor.com/view/cringe-gigan-godzilla-gif-21480788",
						 "https://tenor.com/view/starwarsday-gif-5413754")

dies_from_cringe_triggers = (
	frozenset({"chat", "chatrn"}),
	frozenset({'dies', 'cringe', 'diesofcringe', 'diesfromcringe', "dedchat", "chatded", "dodchet"})
)

@bot.event
async def on_message(message):
	if message.content == 'Rate everyone here 1-10 in terms of looks.' and message.author.id == 692045914436796436 and message.channel.id == 865218220074729512:
		await asyncio.gather(send_normal(message.channel, 'Please go damn fucking somewhere else\n'), message.delete())
		return

	if not await message_mod_check(message, 'on_message', bot):
		if get_nopunct_str(get_nouni_str(message.content)) in dies_from_cringe_triggers[0]:
			await reply_normal(message, ping, rand.choice(dies_from_cringe_gifs))
		
		elif get_nopunct_str(get_nouni_str(message.content)) in dies_from_cringe_triggers[1]:
			await reply_to_what_person_replies_to(message, ping, rand.choice(dies_from_cringe_gifs))

		await bot.process_commands(message)

highlights_blacklist = frozenset({807249494009839706, 804341797345951754, 851101860056006666, 851323588412833892, 855796854612557855, 863689803814797322, 804577720125620246, 807251665857413180, 852434233900924958})

async def handle_on_react(channel_id: int, message_id: int, original_location: str, include_jump: bool = True): 
	global HIGHLIGHTS_WEBHOOKS
	HIGHLIGHTS_WEBHOOK: discord.Webhook = HIGHLIGHTS_WEBHOOKS[bot.get_channel(channel_id).guild.id] if bot.get_channel(channel_id).category_id != 846689740627640371 else HIGHLIGHTS_WEBHOOKS[0]
	if channel_id in highlights_blacklist:
		return
	try:
		content_str = f'<#{channel_id}>\n'
		if include_jump:
			message = await bot.get_channel(channel_id).fetch_message(message_id)
			for reaction in message.reactions:
				if reaction.count >= 4:
					num_person_reacted = len(await reaction.users().filter(lambda x: not x.bot).flatten())
					if num_person_reacted >= 4: # more than 4 actual people must react not bots!
						content_str += f'{num_person_reacted} {reaction.emoji}\n'
			if isinstance(message.author, discord.Member):
				embed = discord.Embed(description=message.content).set_author(name=(message.author.nick or message.author.name), icon_url=message.author.avatar_url)
			elif isinstance(message.author, discord.User):
				embed = discord.Embed(description=message.content).set_author(name=message.author.name, icon_url=message.author.avatar_url)
			embed.add_field(name="Source:", value=f"[Jump!](https://discord.com/channels/{bot.get_channel(channel_id).guild.id}/{channel_id}/{message_id})", inline=False)
			if message.attachments != []:
				attached_image = False
				for attachment in message.attachments:
					if str(attachment.content_type).startswith('image/'):
						if not attached_image:
							embed.set_image(url=attachment.url)
							attached_image = True
						else:
							embed.add_field(name='Attachment:', value=f'[{attachment.filename}]({attachment.url})')
					else:
						embed.add_field(name='Attachment:', value=f'[{attachment.filename}]({attachment.url})')
			embeds = [embed] + message.embeds
			async with reactions_lock:
				if (channel_id, message_id) in reactions_map_dict:
					if content_str == f'<#{channel_id}>\n':
						await HIGHLIGHTS_WEBHOOK.delete_message(reactions_map_dict[(channel_id, message_id)])
						reactions_map_dict.pop((channel_id, message_id))
					else:
						await HIGHLIGHTS_WEBHOOK.edit_message(reactions_map_dict[(channel_id, message_id)], content=content_str, embeds=embeds)
				else:
					if content_str != f'<#{channel_id}>\n':
						sent_msg = await send_normal(HIGHLIGHTS_WEBHOOK, content_str, embeds=embeds, wait=True)
						assert sent_msg is not None
						reactions_map_dict[(channel_id, message_id)] = sent_msg.id
		else:
			if (channel_id, message_id) in reactions_map_dict:
				hlmsg = await bot.get_channel(HIGHLIGHTS_WEBHOOK.channel).fetch_message(reactions_map_dict[(channel_id, message_id)])
				hlembeds = hlmsg.embeds
				hlembeds[0].remove_field(0)
				await HIGHLIGHTS_WEBHOOK.edit_message(reactions_map_dict[(channel_id, message_id)], embeds=hlembeds)
	except:
		print_error(f'{original_location} → handle_on_react')

@bot.event
async def on_raw_reaction_add(payload):
	if payload.guild_id in {846686920108933120, 802619856796516353}:
		await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_reaction_add')

@bot.event
async def on_raw_reaction_remove(payload):
	if payload.guild_id in {846686920108933120, 802619856796516353}:
		await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_reaction_remove')
	
@bot.event
async def on_raw_reaction_clear(payload):
	if payload.guild_id in {846686920108933120, 802619856796516353}:
		await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_reaction_clear')

@bot.event
async def on_raw_message_edit(payload):
	try:
		if not await message_mod_check(payload.cached_message if payload.cached_message is not None else await (await bot.fetch_channel(payload.channel_id)).fetch_message(payload.message_id), 'on_raw_message_edit', bot):
			if payload.guild_id in {846686920108933120, 802619856796516353}:
				await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_message_edit')
	except:
		print_error('on_raw_message_edit')

@bot.event
async def on_raw_message_delete(payload):
	if payload.guild_id in {846686920108933120, 802619856796516353}:
		await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_message_delete', False)

@bot.event
async def on_raw_bulk_message_delete(payload):
	if payload.guild_id in {846686920108933120, 802619856796516353}:
		for message_id in payload.message_ids:
			await handle_on_react(payload.channel_id, message_id, 'on_raw_bulk_message_delete', False)

@bot.event
async def on_command_error(ctx, error):
	if isinstance(error, discord.ext.commands.errors.PrivateMessageOnly):
		await reply_normal(ctx, ping, "Hey! 'ping' is a DM-only command. Please use it in the bot's DM.")
	elif isinstance(error, discord.ext.commands.errors.CommandNotFound):
		await reply_normal(ctx, ping, "Hey! {} not a command name...".format(error.args[0][8:-10]), delete_after=5.0)
	else:
		print_error('command → ' + ctx.command.name, error=error)

def main():
	main_base(globals(), {
		'highlights-map.txt': reactions_map_dict,
		'person-ping.txt': ping
	})
	bot.run("<TOKEN>")
	
if __name__ == '__main__':
	main()