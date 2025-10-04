import discord
import discord.ext.commands
import discord.ext.tasks
import typing
import datetime
import asyncio
import random as rand
from AuxFunctions_For_Bots import	(	
										exec_code_69, error_code_69, 
										get_nopunct_str, get_nouni_str, 
										print_new_cmd_line, print_error_cmd_line, 
										print_error, print_perms, 
										getvar, 
										reply_to_what_person_replies_to, reply_normal, send_normal,
										main_base
									)
from BadWordsRegex import (mod_remove_message, message_mod_check)
import copy

import logging

logging.basicConfig(level=logging.DEBUG, filename='logging.log')

startup_dt = datetime.datetime.now()

ping = dict(getvar("person-ping.txt", {}))
reactions_map_dict = dict(getvar("highlights-map.txt", {}))
reactions_lock = asyncio.locks.Lock()

bot = discord.ext.commands.Bot(case_insensitive=True, command_prefix=["ut/", "Ut/", "uT/", "UT/", "<@828157673458892872>", "<@!828157673458892872>"], 
							   strip_after_prefix=True, intents=discord.Intents(guilds=True, members=True, messages=True, guild_reactions=True), 
							   help_command=None, max_messages=10000)
bot.ping_dict = ping
bot.load_extension('Common_as_Extention')

@bot.event
async def on_ready():
	global highlights_id
	wb = await (await bot.fetch_channel(highlights_id)).webhooks()
	assert len(wb) == 1
	global HIGHLIGHTS_WEBHOOK
	HIGHLIGHTS_WEBHOOK = wb[0]
	

def ut() -> discord.Guild:
	return bot.get_guild(798800852021280770)

def general() -> discord.TextChannel:
	return bot.get_channel(840847339978620948)

def threebabas() -> discord.Guild:
	return bot.get_guild(791511560387952670)

async def del_msg(s: str) -> None:
	await (await get_msg(s)).delete()

async def get_msg(s: str) -> discord.Message:
	chid, msgid = s.split('-')
	return await bot.get_channel(int(chid)).fetch_message(int(msgid))

def me() -> discord.User:
	return bot.get_user(720643266542043207)

def me_ut() -> discord.Member:
	return bot.get_guild(798800852021280770).get_member(720643266542043207)

def add_personal_command(command_name: str, person_role: list[int], not_allowed: list[int], main_rep_text: str, otherwise_text: str = None):
	@bot.command(name=command_name)
	async def personal_command(ctx, times: typing.Optional[int] = 10):
		authroles = []
		if isinstance(ctx.author, discord.User):
			authroles = [role.id for role in bot.get_guild(798800852021280770).get_member(ctx.author.id).roles]
		else:
			authroles = [role.id for role in ctx.author.roles]
		if not_allowed != []:
			for role_bl in not_allowed:
				if role_bl in authroles:
					if otherwise_text is not None:
						await reply_normal(ctx, ping, otherwise_text)
					else:
						print_error_cmd_line(f"@{ctx.author.name} tried to use command `ut/{command_name}` while not having access to `ut/{command_name}`")
					return
		if person_role != []:
			for role_id in person_role:
				if role_id in authroles:
					await reply_to_what_person_replies_to(ctx, ping, main_rep_text * times)
					return
		else:
			await reply_to_what_person_replies_to(ctx, ping, main_rep_text * times)
			return
		if otherwise_text is not None:
			await reply_normal(ctx, ping, otherwise_text)
		else:
			print_error_cmd_line(f"@{ctx.author.name} tried to use command `ut/{command_name}` while not having access to `ut/{command_name}`")
		return

def add_personal_command_permanent(command_name: str, person_role: list[int], not_allowed: list[int], main_rep_text: str, otherwise_text: str = None):
	add_personal_command(command_name, person_role, not_allowed, main_rep_text, otherwise_text)
	with open('personal-commands.txt', 'a', encoding='utf-8') as f:
		f.write(repr((command_name, person_role, not_allowed, main_rep_text, otherwise_text)))
		f.write('\n')
		
with open('personal-commands.txt', 'r', encoding='utf-8') as f:
	for line in f:
		add_personal_command(*eval(line))

@bot.command(name=".")
async def _(ctx, size: typing.Optional[int]=5):
	if 0 < size <= 10:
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
	with open('person-ping.txt', 'w') as f:
		f.write(repr(ping))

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

async def quick_mod_remove(bad_word_name: str, message: discord.Message):
	await mod_remove_message(message.content, bad_word_name, 'message', 'console.', message, (bot.get_channel(798883998012276746) if message.guild.id == 798800852021280770 else bot.get_channel(837719848330330192)))

@bot.command(name="turn-embed-back-on")
async def embed_backaliser(ctx, message: discord.Message):
	await message.edit(suppress=False)

srs_commands_list = []
unimp_cmds_list = []

@bot.command(name="serious-poll", rest_is_raw=True)
async def srs_poll(ctx, *, question_text: str):
	e = discord.Embed(title="SERIOUS POLL.\nTHIS MESSAGES' REACTIONS WILL BE AUTOMATICALLY REMOVED.\nONLY DM TO @ADMIN", description=question_text)
	e.set_author(name=(ctx.author.nick if hasattr(ctx.author, 'nick') and ctx.author.nick is not None else ctx.author.name), icon_url=ctx.author.avatar_url)
	x = await send_normal(ctx, embed=e)
	srs_commands_list.append((x.channel.id, x.id))
	await ctx.message.delete()

@bot.command(name="unimportant-poll", rest_is_raw=True, aliases=['unimportant-poll-hi-pres', 'unimportant-poll-hipres', 'unimportant-poll-hp', 'unimportant-poll-h', 'poll'])
async def nonsrs_poll(ctx, *, question_text: str):
	x = await send_normal(ctx, embed=discord.Embed(title="UNIMPORTANT POLL.\nYOU CAN EITHER VOTE HERE DIRECTLY *OR*  VIA DM TO @ADMIN", description=question_text).set_author(name=(ctx.author.nick if hasattr(ctx.author, 'nick') and ctx.author.nick is not None else ctx.author.name), icon_url=ctx.author.avatar_url))
	unimp_cmds_list.append((x.channel.id, x.id))
	for emoji in ze_emojis:
		await x.add_reaction(emoji)

@bot.command(name='unimportant-poll-l', rest_is_raw=True, aliases=['unimportant-poll-low-pres', 'unimportant-poll-lowpres', 'unimportant-poll-lp', 'unimportant-poll-lo-pres', 'unimportant-poll-lopres'])
async def nonsrs_poll(ctx, *, question_text: str):
	x = await send_normal(ctx, embed=discord.Embed(title="UNIMPORTANT POLL.\nYOU CAN EITHER VOTE HERE DIRECTLY *OR*  VIA DM TO @ADMIN", description=question_text).set_author(name=(ctx.author.nick if hasattr(ctx.author, 'nick') and ctx.author.nick is not None else ctx.author.name), icon_url=ctx.author.avatar_url))
	unimp_cmds_list.append((x.channel.id, x.id))
	for emoji in ze_emojis:
		await x.add_reaction(emoji[::2])
		

@bot.command(name='unimportant-poll-result', aliases=['poll-results', 'poll-result', 'unimportant-poll-results', 'result', 'results'])
async def poll_results(ctx, message: discord.Message):
	reactions = [discord.Reaction(emoji=r.emoji, data={'count': r.count, 'me': r.me}, message=message) for r in message.reactions if r.emoji in ze_emojis]
	if tuple(map(lambda x: x.emoji, reactions)) != ze_emojis:
		await reply_normal(ctx, ping, 'Hey! check if ye sent the correct message...')
		return
	e = discord.Embed(title='Poll Results', description=f'[Jump!]({message.jump_url})')
	users = set()
	_broken = True
	for reaction in reactions:
		broken = True
		async for user in reaction.users():
			if user in users and user.id != bot.user.id:
				break
			else:
				users.add(user)
		else:
			broken = False
		if broken:
			break
	else:
		_broken = False
		total = 0.0
		for reaction in reactions:
			total += reactions_values[reaction.emoji] * reaction.count
		e.add_field(name='Total Score', value=str(total))
		await reply_normal(ctx, ping, embed=e)
	if _broken:
		await reply_normal(ctx, ping, 'Hey! there was atleast one person who multi-voted')


dies_from_cringe_gifs = ("https://tenor.com/view/shrek-frog-dies-from-cringe-gif-21051437", 
						 "https://tenor.com/view/dies-of-cringe-cringe-gif-20747133", 
						 "https://tenor.com/view/dies-of-cringe-gif-21520777",
						 "https://tenor.com/view/lego-indiana-jones-indy-dies-gif-20900557",
						 "https://tenor.com/view/cringe-gigan-godzilla-gif-21480788",
						 "https://tenor.com/view/starwarsday-gif-5413754",
						 "https://tenor.com/view/dead-chat-dead-chat-cat-scream-gif-20859754",
						 "https://tenor.com/view/dead-chat-al1zad3-gif-22610601",
						 "https://tenor.com/view/pacman-gif-21447981",
						 "https://tenor.com/view/dead-chat-gif-21398098",
						 "https://tenor.com/view/chat-dead-text-death-gif-19179369",
						 )

dies_from_cringe_triggers = (
	frozenset({"chat", "chatrn"}),
	frozenset({'dies', 'cringe', 'diesofcringe', 'diesfromcringe', "dedchat", "chatded", "dodchet"})
)

@bot.event
async def on_message(message):
	if not await message_mod_check(message, 'on_message', bot):
		if message.content in {"<@828157673458892872>", "<@!828157673458892872>"}:
			await reply_normal(message, ping, embed=help_embed)
		elif get_nopunct_str(get_nouni_str(message.content)) in dies_from_cringe_triggers[0]:
			await reply_normal(message, ping, rand.choice(dies_from_cringe_gifs))
		elif get_nopunct_str(get_nouni_str(message.content)) in dies_from_cringe_triggers[1]:
			await reply_to_what_person_replies_to(message, ping, rand.choice(dies_from_cringe_gifs))
		await bot.process_commands(message)

highlights_id = 854233370136150017

async def handle_on_react(channel_id: int, message_id: int, original_location: str, include_jump: bool = True, *, reaction_removed=False, dyno_allow=False, cached_message=None): 
	global HIGHLIGHTS_WEBHOOK
	if not reaction_removed and (channel_id, message_id) in srs_commands_list:
		if cached_message is None:
			message = await (await bot.fetch_channel(channel_id)).fetch_message(message_id)
		else:
			message = cached_message
		await message.clear_reactions()
		return
	try:
		content_str = f'<#{channel_id}>\n'
		if include_jump:
			if cached_message is None:
				message = await (await bot.fetch_channel(channel_id)).fetch_message(message_id)
			else:
				message = cached_message
			if (not dyno_allow and message.author.id == 155149108183695360) or tuple([r.emoji for r in message.reactions if r.emoji in ze_emojis]) == ze_emojis:
				return
			for reaction in message.reactions:
				if reaction.count >= 4:
					num_person_reacted = len(await reaction.users().filter(lambda x: not x.bot).flatten())
					if num_person_reacted >= 4: # more than 4 actual people must react not bots!
						content_str += f'{num_person_reacted} {reaction.emoji}\n'
			if isinstance(message.author, discord.Member):
				embed = discord.Embed(description=message.content).set_author(name=(message.author.nick or message.author.name), icon_url=message.author.avatar_url)
			elif isinstance(message.author, discord.User):
				embed = discord.Embed(description=message.content).set_author(name=message.author.name, icon_url=message.author.avatar_url)
			embed.add_field(name="Source:", value=f"[Jump!](https://discord.com/channels/798800852021280770/{channel_id}/{message_id})", inline=False)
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
				hlmsg = await bot.get_channel(highlights_id).fetch_message(reactions_map_dict[(channel_id, message_id)])
				hlembeds = hlmsg.embeds
				hlembeds[0].remove_field(0)
				await HIGHLIGHTS_WEBHOOK.edit_message(reactions_map_dict[(channel_id, message_id)], embeds=hlembeds)
	except:
		print_error(f'{original_location} → handle_on_react')
	finally:
		with open('highlights-map.txt', 'w') as f:
			f.write(repr(reactions_map_dict))

@bot.event
async def on_raw_reaction_add(payload):
	if payload.guild_id == 798800852021280770:
		await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_reaction_add')

@bot.event
async def on_raw_reaction_remove(payload):
	if payload.guild_id == 798800852021280770:
		await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_reaction_remove', reaction_removed=True)
	
@bot.event
async def on_raw_reaction_clear(payload):
	if payload.guild_id == 798800852021280770:
		await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_reaction_clear', reaction_removed=True)

@bot.event
async def on_raw_message_edit(payload):
	try:
		if not await message_mod_check(await (await bot.fetch_channel(payload.channel_id)).fetch_message(payload.message_id), 'on_raw_message_edit', bot):
			if payload.guild_id == 798800852021280770:
				await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_message_edit')
	except:
		print_error('on_raw_message_edit')

@bot.event
async def on_raw_message_delete(payload):
	if payload.guild_id == 798800852021280770:
		await handle_on_react(payload.channel_id, payload.message_id, 'on_raw_message_delete', False)

@bot.event
async def on_raw_bulk_message_delete(payload):
	if payload.guild_id == 798800852021280770:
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

bday_dict = {(23, 6): 720643266542043207, (10, 1): 717717383854161960,
			(29, 11): 510362684752134155, (3, 8): 785168253055533136, 
			(2, 4): 720623253940469771,   (19, 10): 789478817407303710,
			(16, 3): 760394192811327539,  (17, 4): 345163923525468160}

@discord.ext.tasks.loop(minutes=5)
async def dot_spam():
	await bot.wait_until_ready()
	if datetime.datetime.now().hour not in {23, 0, 1, 2, 3, 4, 5, 6, 7}:
		await send_normal(bot.get_channel(828153607911243786), ".")

ze_emojis = []

@dot_spam.before_loop
async def be4_dots():
	await bot.wait_until_ready()
	global ze_emojis
	ze_emojis = (await bot.fetch_guild(811221442204401664)).emojis[-9:]
	global reactions_values
	reactions_values =  {
							ze_emojis[0]: -1.0,		ze_emojis[1]: -0.75,	ze_emojis[2]: -0.5, 
							ze_emojis[3]: -0.25,	ze_emojis[4]: 0.0,		ze_emojis[5]: 0.25, 
							ze_emojis[6]: 0.5,		ze_emojis[7]: 0.75,		ze_emojis[8]: 1
						}


total_message_count_updated = int(getvar('total-message-count-updated.txt', 0))
current_session_message_count_updated = 0

nosendchannels = {798809017384304700, 803867145317908511, 832485076087472169, 832485250713124944, 798883998012276746, 835073322051043349, 840888953396658196}

@discord.ext.tasks.loop(hours=1)
async def message_count_loop():
	return
	try:
		await bot.wait_until_ready()
		s = datetime.datetime.now()
		ut = bot.get_guild(798800852021280770)
		message_count_channel = ut.get_channel(840886147374645248)
		totals_dict = {}
		totals_list = []
		message_count_messages_author_id_list = await message_count_channel.history().map(lambda x: x.author.id).flatten()
		await message_count_channel.delete_messages(await message_count_channel.history(limit=None).filter(lambda x: x.author==828157673458892872).flatten())
		for channel in ut.text_channels:
			try:
				if channel.id != 840886147374645248:
					message_list = list(await channel.history(limit=None).flatten())
					
					person_number_character_sent = {author_id: message_author_id_list.count(author_id) for author_id in {*message_author_id_list}}
					if channel.id not in nosendchannels:
						await send_normal(message_count_channel, embed=discord.Embed(title=f"#{channel.name}", description='\n'.join([f"<@{k}> has made {v} messages" for k, v in sorted(person_number_messages_sent.items(), key=lambda item: (-item[1], -item[0]))]), colour=discord.Colour.random()).add_field(name=f"Total Messages in #{channel.name}", value=str(len(message_author_id_list))))
				else:
					person_number_messages_sent = {author_id: message_count_messages_author_id_list.count(author_id) for author_id in {*message_count_messages_author_id_list}}
				for	person, nummsg in person_number_messages_sent.items():
					totals_dict.setdefault(person, 0)
					totals_dict[person] += nummsg
				totals_list.append((channel.name, person_number_messages_sent))
			except Exception:
				print_error('message_count_loop → inner')
		global current_session_message_count_updated
		global total_message_count_updated
		current_session_message_count_updated += 1
		total_message_count_updated += 1
		await send_normal(message_count_channel, embed=discord.Embed(title="Total Messages by each user", description='\n'.join([f"<@{k}> has made {v} messages" for k, v in sorted(totals_dict.items(), key=lambda item: -item[1])]), colour=discord.Colour.random()).add_field(name="Total messages in the whole of Unlimited Talks:", value=str(sum(totals_dict.values()))).set_footer(text=f"Last Updated at: {datetime.datetime.now()}\nNumber of Updates in current session: {current_session_message_count_updated}\n Number of Total Updats of #message-count: {total_message_count_updated}"))
		with open('total-message-count-updated.txt', 'w') as f:
			f.write(str(total_message_count_updated))
		with open(f'C:\\Users\\bhave\\source\\repos\\UT_BOT\\UT_BOT\\message-count-logs\\message count {datetime.datetime.now().date()} {datetime.datetime.now().hour}-00-00.txt', 'a') as f:
			for (n, d) in totals_list:
				f.write(f"#{n}: {str(d)}\n")
			f.write('\n')
			f.write(str(dict(sorted(totals_dict.items(), key=lambda item: -item[1]))))
			f.write(f"\n\ntotal message-count updates: {total_message_count_updated}\ncurrent-session message-count updates: {current_session_message_count_updated}\nTime of Update: {datetime.datetime.now()}")
		print_new_cmd_line(f"-----------------------------------------------------------------------------------------------------------------------\nStarted at: {s}\nTotal message-count updates: {total_message_count_updated}\nCurrent-session message-count updates: {current_session_message_count_updated}\nTime of Update: {datetime.datetime.now()}\n-----------------------------------------------------------------------------------------------------------------------")
	except Exception:
		print_error('message_count_loop')

@discord.ext.tasks.loop(hours=1)
async def letter_count_loop():
	try:
		await bot.wait_until_ready()
		ut = bot.get_guild(798800852021280770)
		letter_count_channel = bot.get_channel(853128242320244756)


	except Exception:
		print_error('letter_count_loop')

@letter_count_loop.before_loop
async def before_letter_count_start():
	nexthour_datetime = datetime.datetime.now().replace(minute=0, second=0, microsecond=0)
	if nexthour_datetime <= datetime.datetime.now():
		nexthour_datetime += datetime.timedelta(hours=1)
	while nexthour_datetime - datetime.datetime.now() >= datetime.timedelta(seconds=20):
		await asyncio.sleep(1)
	while nexthour_datetime - datetime.datetime.now() >= datetime.timedelta(seconds=1):
		await asyncio.sleep(0.1)
	while datetime.datetime.now() < nexthour_datetime:
		pass

def main():
	dot_spam.start()
	main_base(globals(), {
		'highlights-map.txt': reactions_map_dict,
		'person-ping.txt': ping
	})
	bot.run("<TOKEN>")

if __name__ == '__main__':
	main()
