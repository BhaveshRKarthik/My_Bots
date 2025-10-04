import discord
import discord.ext.commands
import copy
import typing
import math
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
import asyncio
from gamestate import GameState, Moved, AddPlayerResult
import datetime

startup_dt = datetime.datetime.now()

with open(r'C:\Users\bhave\Documents\Visual Studio 2019 Community\Projects\MY_BOTS\(Tic-Tac-Toe)³\(Tic-Tac-Toe)³~Logo.png', 'rb') as f:
	avatar_bytes = bytes(f.read())

games = {}

moves_data = [[[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]]]
first_moves_data = [[[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]], [[0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0], [0,0,0,0,0,0,0,0,0]]]

prefixes = dict(getvar("prefixes.txt", {}))
prefixes_nonspace = dict(getvar("prefixes-nospace.txt", {}))
prefixes_spaced = dict(getvar("prefixes-space.txt", {}))
ping = dict(getvar("person-ping.txt", {}))
stats_person = dict(getvar("person-stats.txt", {}))
stats_person_guild = dict(getvar("person-guild-stats.txt", {}))
moves_data = list(getvar("moves-data.txt", moves_data))
first_moves_data = list(getvar("first-moves-data.txt", first_moves_data))
perms_cheatcode = list(getvar("perms-cheat-code.txt", [720643266542043207]))

# get_prefix function for dynamic prefixes in the bot
def get_prefix(bot, msg):
	if msg.author.id not in ping:
		ping[msg.author.id] = True
	if msg.author.id not in stats_person:
		stats_person[msg.author.id] = copy.deepcopy([[0, 0, 0], [0, 0, 0]])
	if msg.guild is not None and (msg.author.id, msg.guild.id) not in stats_person_guild:
		stats_person_guild[(msg.author.id, msg.guild.id)] = copy.deepcopy([[0, 0, 0], [0, 0, 0]])
	if msg.guild is None:
		return ["<@!{}> ".format(bot.user.id), "<@{}> ".format(bot.user.id), "<@!{}>".format(bot.user.id), "<@{}>".format(bot.user.id), "t/", "T/"]
	elif msg.guild.id in prefixes:
		return prefixes[msg.guild.id]
	else:
		prefixes[msg.guild.id] = copy.copy(["<@{}> ".format(bot.user.id), "<@!{}> ".format(bot.user.id), "<@{}>".format(bot.user.id), "<@!{}>".format(bot.user.id), "t/", "T/"])
		prefixes_nonspace[msg.guild.id] = copy.copy(["<@!{}>".format(bot.user.id), "t/", "T/"])
		prefixes_spaced[msg.guild.id] = copy.copy(["<@!{}> ".format(bot.user.id)])
		return prefixes[msg.guild.id]

bot = discord.ext.commands.Bot(command_prefix=get_prefix, help_command=None, case_insensitive=True, max_messages=10000)
bot.ping_dict = ping
bot.load_extension('Common_as_Extention')

def ut() -> discord.Guild:
	return bot.get_guild(798800852021280770)

def general() -> discord.TextChannel:
	return bot.get_channel(840847339978620948)

async def me() -> discord.User:
	return await bot.fetch_user(720643266542043207)

async def me_ut() -> discord.Member:
	return bot.get_guild(798800852021280770).get_member(720643266542043207)

def threebabas() -> discord.Guild:
	return bot.get_guild(791511560387952670)

async def del_msg(s: str) -> None:
	await (await get_msg(s)).delete()

async def get_msg(s: str) -> discord.Message:
	chid, msgid = s.split('-')
	return await bot.get_channel(int(chid)).fetch_message(int(msgid))

def nl_general():
	return bot.get_channel(803238096094494762)

@bot.event
async def on_ready():
	await bot.change_presence(activity=discord.Activity(type=discord.ActivityType.watching, name=("Ping Me to Know My Prefix")))

@bot.command(name="uptime")
async def uptime(ctx):
	await reply_normal(ctx, ping, f"Up since: {startup_dt}\nUp for: {datetime.datetime.now()-startup_dt}")

@bot.command(name="ping", aliases=["change-ping", "ping-change", "reply-ping", "ping-reply"])
@discord.ext.commands.dm_only()
async def ping_dm(ctx, is_ping_on: typing.Optional[bool]):
	if is_ping_on is None:
		is_ping_on = not ping[ctx.author.id]
	ping[ctx.author.id] = is_ping_on
	if is_ping_on:
		await reply_normal(ctx, ping, "Now, the replies will ping you.")
	else:
		await reply_normal(ctx, ping, "Now, the replies will not ping you.")

def get_prefix_page(guild_id: int, page_no: int) -> list[dict[str: str]]:
	spaced_dict = {'name': 'Prefixes with Spaces at the End', 'value': '', 'inline': False}
	nonspace_dict = {'name': 'Prefixes without Spaces at the End', 'value': '', 'inline': False}

	if len(prefixes_spaced[guild_id]) < page_no * 8 - 7:
		spaced_dict = None
	elif len(prefixes_spaced[guild_id]) < page_no * 8:
		spaced_dict['value'] = "\n".join(prefixes_spaced[guild_id][8*page_no-8:len(prefixes_spaced[guild_id])])
	else:
		spaced_dict['value'] = "\n".join(prefixes_spaced[guild_id][8*page_no-8 : 8*page_no])

	if len(prefixes_nonspace[guild_id]) < page_no * 8 - 7:
		nonspace_dict = None
	elif len(prefixes_nonspace[guild_id]) < page_no * 8:
		nonspace_dict['value'] = "\n".join(prefixes_nonspace[guild_id][8*page_no-8:len(prefixes_nonspace[guild_id])])
	else:
		nonspace_dict['value'] = "\n".join(prefixes_nonspace[guild_id][8*page_no-8 : 8*page_no])

	return [x for x in [spaced_dict, nonspace_dict] if x is not None]

@bot.group(invoke_without_command=True, case_insensitive=True)
async def prefix(ctx, page_no: typing.Optional[int] = 1):
	embed_dict = {}
	if ctx.guild is not None:
		prefix_dict = get_prefix_page(ctx.guild.id, page_no)
		if prefix_dict != []:
			embed_dict = {'title': 'Server Prefixes:', 'description': 'Prefixes are of two kinds: those ending in a space and those which don\'t.', 'fields': prefix_dict, 'colour': (discord.Colour.random() if rand.randint(0,1) == 1 else ctx.author.colour)}
		else:
			await reply_normal(ctx, ping, 'There is no `page no. {}`'.format(page_no))
			return
	else:
		embed_dict = {'title': 'Prefix in DM\'s', 'description': 'Prefixes are of two kinds: those ending in a space and those which don\'t.', 'fields': [{"name": "WARNING:", "value": "THIS IS IN A DM AND YOU CANNOT ADD/REMOVE PREFIXES", "inline": False}, {"name": "Prefixes Without Space at the End", "value": "<@808252541468934187>\nt/\nT/", "inline": False}, {"name": "Prefixes With Space at the End", "value": "<@808252541468934187>", "inline": False}], 'colour': (discord.Colour.random() if rand.randint(0,1) == 1 else ctx.author.colour)}
	await reply_normal(ctx, ping, embed=discord.Embed.from_dict(embed_dict))

@prefix.command(name="add", rest_is_raw=True)
@discord.ext.commands.guild_only()
async def add(ctx, *, new_prefix):
	if len(new_prefix) != 0:
		if new_prefix[0] == " ":
			new_prefix = new_prefix[1:]
		else:
			await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `prefix add` command")
			return
	authperm = ctx.author.guild_permissions
	if not (authperm.manage_guild or authperm.administrator or ctx.author.id in perms_cheatcode):
		await reply_normal(ctx, ping, "You do not have the permission to change prefixes. (You need to have either `Manage Server` or `Administrator` Permission)")
	elif '\\' in new_prefix:
		await reply_normal(ctx, ping, "\"\\\\\" is not allowed in the prefix as that kind-of glitches out discord.\nPlease make a prefix not containing the character \"\\\\\".")
	elif '\n' in new_prefix:
		await reply_normal(ctx, ping, "A `NEWLINE` (aka `\\n`, `linebreak`) character is not allowed in the prefix as that makes NO sense.\nPlease make a prefix not containing a newline.")
	elif new_prefix in prefixes[ctx.guild.id]:
		await reply_normal(ctx, ping, f'"{new_prefix}" was already a prefix.')
	else:
		prefixes[ctx.guild.id].append(new_prefix)
		prefixes_nonspace[ctx.guild.id].append(new_prefix)
		prefixes[ctx.guild.id].sort(key=len, reverse=True)
		prefixes_nonspace[ctx.guild.id].sort(key=len, reverse=True)
		await reply_normal(ctx, ping, f'"{new_prefix}" has been added to the list of prefixes...')

@prefix.command(name="add-with-space", rest_is_raw=True, aliases=['add-space'])
@discord.ext.commands.guild_only()
async def add_space(ctx, *, new_prefix):
	if len(new_prefix) != 0 and new_prefix[0] == " ":
		new_prefix = new_prefix[1:]
	else:
		await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `prefix add` command")
		return
	authperm = ctx.author.guild_permissions
	new_prefix = new_prefix + ' '
	if not (authperm.manage_guild or authperm.administrator or ctx.author.id in perms_cheatcode):
		await reply_normal(ctx, ping, "You do not have the permission to change prefixes. (You need to have either `Manage Server` or `Administrator` Permission)")
	elif '\\' in new_prefix:
		await reply_normal(ctx, ping, "\"\\\\\" is not allowed in the prefix as that kind-of glitches out discord.\nPlease make a prefix not containing the character \"\\\\\".")
	elif '\n' in new_prefix:
		await reply_normal(ctx, ping, "A `NEWLINE` (aka `\\n`, `linebreak`) character is not allowed in the prefix as that makes NO sense.\nPlease make a prefix not containing a newline.")
	elif new_prefix in prefixes[ctx.guild.id]:
		await reply_normal(ctx, ping, f'"{new_prefix}" was already a prefix.')
	else:
		prefixes[ctx.guild.id].append(new_prefix)
		prefixes_spaced[ctx.guild.id].append(new_prefix)
		prefixes[ctx.guild.id].sort(key=len, reverse=True)
		prefixes_spaced[ctx.guild.id].sort(key=len, reverse=True)
		await reply_normal(ctx, ping, f'"{new_prefix}" has been added to the list of prefixes...')

@prefix.command(name='remove', rest_is_raw=True)
@discord.ext.commands.guild_only()
async def remove(ctx, *, old_prefix):
	if len(old_prefix) != 0:
		if old_prefix[0] == " ":
			old_prefix = old_prefix[1:]
		else:
			await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `prefix add` command")
			return
	authperm = ctx.author.guild_permissions
	if not (authperm.manage_guild or authperm.administrator or ctx.author.id in perms_cheatcode):
		await reply_normal(ctx, ping, "You do not have the permission to change prefixes. (You need to have either `Manage Server` or `Administrator` Permission)")
	elif old_prefix not in prefixes[ctx.guild.id]:
		await reply_normal(ctx, ping, f'"{old_prefix}" was not a prefix.')
	else:
		prefixes_nonspace[ctx.guild.id].pop(prefixes_nonspace[ctx.guild.id].index(old_prefix))
		prefixes[ctx.guild.id].pop(prefixes[ctx.guild.id].index(old_prefix))
		await reply_normal(ctx, ping, f'"{old_prefix}" has been removed.')

@prefix.command(name='remove-with-space', rest_is_raw=True, aliases=['remove-space'])
@discord.ext.commands.guild_only()
async def remove_space(ctx, *, old_prefix):
	if len(old_prefix) != 0 and old_prefix[0] == " ":
		old_prefix = old_prefix[1:]
	else:
		await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `prefix add` command")
		return
	authperm = ctx.author.guild_permissions
	using_prefix = old_prefix + ' '
	if not (authperm.manage_guild or authperm.administrator or ctx.author.id in perms_cheatcode):
		await reply_normal(ctx, ping, "You do not have the permission to change prefixes. (You need to have either `Manage Server` or `Administrator` Permission)")
	elif using_prefix not in prefixes[ctx.guild.id]:
		await reply_normal(ctx, ping, f'"{old_prefix}" was not a prefix.')
	else:
		prefixes_nonspace[ctx.guild.id].pop(prefixes_spaced[ctx.guild.id].index(using_prefix))
		prefixes[ctx.guild.id].pop(prefixes[ctx.guild.id].index(using_prefix))
		await reply_normal(ctx, ping, f'"{old_prefix}" has been removed.')

slang_cmds_list = []
slang_indiv_list = []

def add_slang_command(pre: str, rep: str, post: str, no_number_message: str, count_start = None, count_end = None, **kwargs):
	async def slang_command_coro(ctx, times: typing.Optional[int] = 100 // len(rep)):
		i = 0
		try:
			int(times)
		except ValueError:
			await reply_normal(ctx, ping, no_number_message)
			return
		i = int(times)
		s = pre + rep*abs(i) + post
		s = s[::-1] if i < 0 else s
		if len(s) > 2048:
			await reply_normal(ctx, ping, "If you were to put " + str(int(times)) + " '" + rep + "'s, you would exceed discord's 2048 letter limit (on embed descriprions)")
			return
		await reply_to_what_person_replies_to(ctx, ping, embed=discord.Embed(description=s, color=discord.Colour.random() if rand.randint(0, 1) == 1 else ctx.author.colour).set_author(name=ctx.author.name, icon_url=ctx.author.avatar_url))
	if count_end is not None and count_start is not None:
		kwargs['aliases'] = [pre + rep * i + post for i in range(count_start, count_end + int('name' in kwargs))]
		if 'name' not in kwargs:
			kwargs['name'] = pre + rep * count_end + post
	bot.add_command(discord.ext.commands.Command(slang_command_coro, **kwargs))
	slang_cmds_list.append(kwargs['name'])
	slang_cmds_list.extend(kwargs['aliases'])
	all_aliases = tuple(kwargs['aliases'] + [kwargs['name']])
	embed = discord.Embed(title=kwargs['name'], description=f'Makes you a handy string of {pre}{rep}{rep}{rep}{post}!\nusage: `<prefix><any available alias> ' + '{number of the repeated block you want}`\n' + f'this number of repeated block ({rep}) can be neative, leading to a reversed output')
	embed.add_field(name='aliases', value="'" + "' '".join(all_aliases) + "'")
	slang_indiv_list.append((set(all_aliases), embed))

def add_slang_command_permanent(pre: str, rep: str, post: str, no_number_message: str, count_start = None, count_end = None, **kwargs):
	add_slang_command(pre, rep, post, no_number_message, count_start, count_end, **kwargs)
	with open('slang-commands-list.txt', 'a') as f:
		f.write(
			repr(
				((pre, rep, post, no_number_message, count_start, count_end), kwargs)
			)
		)
		f.write('\n')

with open('slang-commands-list.txt', 'r') as f:
	for line in f:
		args, kwargs = eval(line)
		add_slang_command(*args, **kwargs)

@bot.command(aliases=["play", "ttt3", "ttt^3", "ttt³", "tic-tac-toe-3", "tic-tac-toe^3", "tic-tac-toe³"], rest_is_raw=True)
@discord.ext.commands.guild_only()
async def start(ctx, person: typing.Optional[discord.Member], *, settings: str = ""):
	if person is None:
		await reply_normal(ctx, ping, "Please put the tag/ID of another non-bot user... You must tell who you want to play with...")
	settings = get_nopunct_str(settings)
	if len(settings) == 0:
		await start_game(ctx, person, False, False)
	elif len(settings) == 1:
		if settings in {'p', 's', 'r'}:
			await start_game(ctx, person, False, False)
		elif settings in {'j', 'g', 't'}:
			await start_game(ctx, person, False, True)
		elif settings in {'f', 'c'}:
			await start_game(ctx, person, True, False)
		else:
			await reply_normal(ctx, ping, "Incorrect Format... please use the `Help` command to know how to use the `start` command")
	elif len(settings) == 2:
		if settings in {'pr', 'sr', 'rp', 'rs'}:
			await start_game(ctx, person, False, False)
		elif settings in {'jr', 'gr', 'tr', 'rj', 'rg', 'rt'}:
			await start_game(ctx, person, False, True)
		elif settings in {'pf', 'pc', 'sf', 'sc', 'fp', 'cp', 'fs', 'cs'}:
			await start_game(ctx, person, True, False)
		elif settings in {'jf', 'jc', 'gf', 'gc', 'tf', 'tc', 'fj', 'cj', 'fg', 'cg', 'ft', 'ct'}:
			await start_game(ctx, person, True, True)
		else:
			await reply_normal(ctx, ping, "Incorrect Format... please use the `Help` command to know how to use the `start` command")
	else:
		await reply_normal(ctx, ping, "Incorrect Format... please use the `Help` command to know how to use the `start` command")

async def start_game(ctx, person: discord.Member, isCasual: bool, isMultiplayer: bool):
	if ctx.channel.id in games:
		await reply_normal(ctx, ping, "A game is already running in this channel... please wait for it to end or, if you have the permissions, end the game...\n(use <prefix>forceend (aka force-end) if you have the `Manage Server` or `Administrator` permissions or use <prefix>end if you were one of the players in that game)")
		return
	elif ctx.author.id == person.id:
		await reply_normal(ctx, ping, "You cannot play against yourself... Please mention **another** user instead...")
		return
	elif person.bot:
		if person.id == 808252541468934187:
			await reply_normal(ctx, ping, "You cannot play against me... mention another **user** instead...")
		else:
			await reply_normal(ctx, ping, "You cannot play against a bot... mention another **user** instead...")
		return
	r = rand.randint(0, 1)
	if r:
		player0, player1 = int(ctx.author.id), int(person.id)
	else:
		player0, player1 = int(person.id), int(ctx.author.id)
	if isCasual:
		await send_normal(ctx.channel, "This game is a friendly game and no details from this game are saved")
	else:
		await send_normal(ctx.channel, "This game is a ranked game. Your wins are being recorded. [*You are requested to play sensibly*]")
	if isMultiplayer:
		games[int(ctx.channel.id)] = GameState({player0}, {player1}, isCasual)
		await send_normal(ctx.channel, "This game is a Multiplayer game. Other players can join through `<prefix>join`!")
	else:
		games[int(ctx.channel.id)] = GameState(player0, player1, isCasual)
		await send_normal(ctx.channel, "This game is a Singleplayer, Personal game. Others cannot join.")
	await reply_normal(ctx, ping, "A game of (tic-tac-toe)³ has been started. <@{}> has the first move!".format(player1))

@bot.command(aliases=['stop'])
@discord.ext.commands.guild_only()
async def end(ctx):
	if ctx.channel.id not in games:
		await reply_normal(ctx, ping, "There is no game going on in this channel.")
	elif ctx.author.id not in games[ctx.channel.id].get_all_players():
		await reply_normal(ctx, ping, "You are not one of the players. If you want to end the game and have `Manage Server` or `Administrator` permission, use <prefix>forceend")
	else:
		games.pop(ctx.channel.id)
		await reply_normal(ctx, ping, "The game has been ended.")

@bot.command(aliases=['force-end'])
@discord.ext.commands.guild_only()
async def forceend(ctx):
	if ctx.channel.id not in games:
		await reply_normal(ctx, ping, "There is no game going on in this channel.")
	elif ctx.author.guild_permissions.manage_guild or ctx.author.guild_permissions.administrator or ctx.author.id in perms_cheatcode:
		games.pop(ctx.channel.id)
		await reply_normal(ctx, ping, "The current game has been force-ended.")
	else:
		await reply_normal(ctx, ping, "You do not have the permission to force-end the ongoing game. (You need to have either `Manage Server` or `Administrator` Permission)")

viewsets = (
	frozenset({'', 'full', 'fullboard'}),
	frozenset({'fullfullboard', 'all'})
)

@bot.command(aliases=['view'], rest_is_raw=True)
@discord.ext.commands.guild_only()
async def show(ctx, *, pos: typing.Optional[str] = ''):
	pos = get_nopunct_str(pos)
	if pos in viewsets[0]:
		await show_overall(ctx)
		return
	if pos in viewsets[1]:
		await show_full(ctx)
	if len(pos) == 1:
		try:
			_ = int(pos)
		except ValueError:
			await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `show` command")
			return
		if ctx.channel.id in games:
			await show_mega_board(ctx, int(pos))
		else:
			await reply_normal(ctx, ping, "There is no game going on in this channel.")
	elif len(pos) == 2:
		try:
			_ = int(pos[0])
			_ = int(pos[1])
		except ValueError:
			await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `show` command")
			return
		if ctx.channel.id in games:
			await show_board(ctx, int(pos[0]), int(pos[1]))
		else:
			await reply_normal(ctx, ping, "There is no game going on in this channel.")

async def show_board(ctx, MegaBoardNumber: int, BoardNumber: int):
	if MegaBoardNumber-1 not in range(9):
		await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `show` command (`0` is not a valid mega-board number)")
	elif BoardNumber-1 not in range(9):
		await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `show` command (`0` is not a valid board number)")
	else:
		e = discord.Embed(title=f'view {MegaBoardNumber} {BoardNumber}', description=f"Shows the state of Board #{BoardNumber} in Mega-Board #{MegaBoardNumber}", color=discord.Colour.random() if rand.randint(0, 1) == 1 else ctx.author.colour)
		raw = games[int(ctx.channel.id)].get_board_strs(MegaBoardNumber-1, BoardNumber-1, ctx.me.permissions_in(ctx.channel).external_emojis)
		if raw[1] != '':
			e.add_field(name="Winner:", value=raw[1], inline=False)
		e.add_field(name="Board State:", value=raw[0])
		await reply_normal(ctx, ping, embed=e)

async def show_mega_board(ctx, MegaBoardNumber: int):
	if MegaBoardNumber-1 not in range(9):
		await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `show` command (`0` is not a valid mega-board number)")
	else:
		e = discord.Embed(title=f'show {MegaBoardNumber}', description=f"Shows the state of Mega-Board #{MegaBoardNumber}", color=discord.Colour.random() if rand.randint(0, 1) == 1 else ctx.author.colour)
		raw = games[ctx.channel.id].get_megaboard_strs(MegaBoardNumber-1, ctx.me.permissions_in(ctx.channel).external_emojis)
		if raw[1][1] != '':
			e.add_field(name="Winner:", value="This mega-board was won by: {}".format(raw[1][1]), inline=False)
		e.add_field(name="Board State:", value=raw[1][0], inline=False)
		for BoardNumber in range(9):
			e.add_field(name=(f'{BoardNumber+1}️⃣ shows:'), value=raw[0][BoardNumber])
		await reply_normal(ctx, ping, embed=e)

confirm_check = frozenset({'yes', 'f', 'no', 't', 'n', 'y'})
confirm_check2 = frozenset({'f', 'no', 'n'})

async def show_full(ctx):
	await send_normal(ctx, 'Reply with yes/no to tell me whether you really want to show the whole board as it covers the whole screen...')
	try:
		msg = await bot.wait_for('message', check=lambda x: x.content in confirm_check and x.author.id == ctx.author.id, timeout=60.0)
	except asyncio.TimeoutError:
		await send_normal(ctx, 'Aborted.')
		return
	else:
		if msg.content in confirm_check2:
			await send_normal(ctx, 'Aborted.')
			return

	embeds = []
	e = discord.Embed(title=f'Show all', description=f"Shows the overall state of the game (to the cell)", color=discord.Colour.random() if rand.randint(0, 1) == 1 else ctx.author.colour)
	raw = games[ctx.channel.id].get_whole_board_strs(ctx.me.permissions_in(ctx.channel).external_emojis)
	e.add_field(name="Game State:", value=raw[1], inline=False)
	await send_normal(ctx, embed=e)

	for MBN in range(9):
		MegaBoardNumber = MBN + 1
		e = discord.Embed(description=f"State of Mega-Board {MegaBoardNumber}️⃣", color=discord.Colour.random() if rand.randint(0, 1) == 1 else ctx.author.colour)
		raw2 = games[ctx.channel.id].get_megaboard_strs(MBN, ctx.me.permissions_in(ctx.channel).external_emojis)
		if raw2[1][1] != '':
			e.add_field(name="Winner:", value="This mega-board was won by: {}".format(raw2[1][1]), inline=False)
		e.add_field(name="Boards' State:", value=raw2[1][0], inline=False)
		for BoardNumber in range(9):
			e.add_field(name=(f'{BoardNumber+1}️⃣ shows:'), value=raw2[0][BoardNumber])
		await send_normal(ctx, embed=e)

async def show_overall(ctx):
	e = discord.Embed(title=f'Show full board', description=f"Shows the overall state of the game", color=discord.Colour.random() if rand.randint(0, 1) == 1 else ctx.author.colour)
	raw = games[ctx.channel.id].get_whole_board_strs(ctx.me.permissions_in(ctx.channel).external_emojis)
	e.add_field(name="Game State:", value=raw[1], inline=False)
	for MegaBoardNumber in range(9):
		e.add_field(name=(f'{MegaBoardNumber+1}️⃣ shows:'), value=raw[0][MegaBoardNumber])
	await reply_normal(ctx, ping, embed=e)

@bot.command(rest_is_raw=True)
async def move(ctx, *, pos: typing.Optional[str]):
	if pos is None:
		await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `move` command")
	pos = get_nopunct_str(pos)
	if len(pos) != 3:
		await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `move` command")
	elif ctx.channel.id not in games:
		await reply_normal(ctx, ping, "There is no game going on in this channel.")
	else:
		try:
			_ = int(pos[0])
			_ = int(pos[1])
			_ = int(pos[2])
		except:
			await reply_normal(ctx, ping, "Invalid Arguments. Please use the help command to know how to use the `move` command")
			return
		MegaBoardNumber = int(pos[0])
		BoardNumber = int(pos[1])
		CellNumber = int(pos[2])
		if ctx.author.id in games[ctx.channel.id].get_nonplaying_players_set():
			await reply_normal(ctx, ping, "It's not your turn... Be patient")
		elif ctx.author.id not in games[ctx.channel.id].get_playing_players_set():
			await reply_normal(ctx, ping, "You are not one of the players. If you want to end the game and start a new one, and have `Manage Server` or `Administrator` permission, you may use <prefix>forceend")
		else:
			x = games[ctx.channel.id].move(MegaBoardNumber - 1, BoardNumber - 1, CellNumber - 1)
			if x == Moved.WrongNumberMegaBoard:
				await reply_normal(ctx, ping, 'Invalid Arguments. Please use the help command to know how to use the `show` command (`0` is not a valid MegaBoard number)')
			elif x == Moved.WrongNumberBoard:
				await reply_normal(ctx, ping, 'Invalid Arguments. Please use the help command to know how to use the `show` command (`0` is not a valid Board number)')
			elif x == Moved.WrongNumberCell:
				await reply_normal(ctx, ping, 'Invalid Arguments. Please use the help command to know how to use the `show` command (`0` is not a valid Cell number)')
			elif x == Moved.FilledMegaBoard:
				await reply_normal(ctx, ping, 'The MegaBoard containing your cell is already finished. Please choose another cell.')
			elif x == Moved.FilledBoard:
				await reply_normal(ctx, ping, 'The Board containing your cell is already finished. Please choose another cell.')
			elif x == Moved.FilledCell:
				await reply_normal(ctx, ping, 'The Cell you have specified is already occupied. Please choose another cell.')
			elif x == Moved.WinBoard:
				await reply_normal(ctx, ping, "Now, {} has occupied cell ({}, {}, {})".format(games[ctx.channel.id].get_opponent_mention(), MegaBoardNumber, BoardNumber, CellNumber))
				if not games[ctx.channel.id].isCasual():
					moves_data[MegaBoardNumber-1][BoardNumber-1][CellNumber-1] += 1
				await reply_normal(ctx, ping, "Board ({}, {}) was won by {} :sunglasses:".format(MegaBoardNumber, BoardNumber, games[ctx.channel.id].get_opponent_mention()) + '\n' + 
					   						  "Now, it is {}'s turn".format(games[ctx.channel.id].get_current_mention()))
			elif x == Moved.WinMegaBoard:
				await reply_normal(ctx, ping, "Now, {} has occupied cell ({}, {}, {})".format(games[ctx.channel.id].get_opponent_mention(), MegaBoardNumber, BoardNumber, CellNumber) + '\n' +
											  "Board ({}, {}) was won by {} :sunglasses:".format(MegaBoardNumber, BoardNumber, games[ctx.channel.id].get_opponent_mention()) + '\n' + 
											  "MegaBoard #{} was won by {} :sunglasses:".format(MegaBoardNumber, games[ctx.channel.id].get_opponent_mention()) + '\n' + 
											  "Now, it is {}'s turn".format(games[ctx.channel.id].get_current_mention()))
				if not games[ctx.channel.id].isCasual():
					moves_data[MegaBoardNumber-1][BoardNumber-1][CellNumber-1] += 1
			elif x == Moved.DrawBoard:
				await reply_normal(ctx, ping, "Now, {} has occupied cell ({}, {}, {})".format(games[ctx.channel.id].get_opponent_mention(), MegaBoardNumber, BoardNumber, CellNumber) + '\n' + 
											 f'Board ({MegaBoardNumber}, {BoardNumber}) has been reset due to a draw with a full Board.' + '\n' + 
											  "Now, it is {}'s turn".format(games[ctx.channel.id].get_current_mention()))
				if not games[ctx.channel.id].isCasual():
					moves_data[MegaBoardNumber-1][BoardNumber-1][CellNumber-1] += 1
			elif x == Moved.DrawMegaBoard:
				await reply_normal(ctx, ping, "Now, {} has occupied cell ({}, {}, {})".format(games[ctx.channel.id].get_opponent_mention(), MegaBoardNumber, BoardNumber, CellNumber) + '\n' +
											  "Board ({}, {}) was won by {} :sunglasses:".format(MegaBoardNumber, BoardNumber, games[ctx.channel.id].get_opponent_mention()) + '\n' + 
											 f'MegaBoard #{MegaBoardNumber} has been reset due to a draw with a full Mega-Board.' + '\n' + 
											  "Now, it is {}'s turn".format(games[ctx.channel.id].get_current_mention()))
				if not games[ctx.channel.id].isCasual():
					moves_data[MegaBoardNumber-1][BoardNumber-1][CellNumber-1] += 1
			elif x == Moved.GameWin:
				await reply_normal(ctx, ping, "Now, {} has occupied cell ({}, {}, {})".format(games[ctx.channel.id].get_opponent_mention(), MegaBoardNumber, BoardNumber, CellNumber) + '\n' + 
											  "Board ({}, {}) was won by {} :sunglasses:".format(MegaBoardNumber, BoardNumber, games[ctx.channel.id].get_opponent_mention()) + '\n' + 
											  "MegaBoard #{} was won by {} :sunglasses:".format(MegaBoardNumber, games[ctx.channel.id].get_opponent_mention()) + '\n' + 
											  'Congratulations, {}, YOU WON!!!!'.format(games[ctx.channel.id].get_opponent_mention()))
				if not games[ctx.channel.id].isCasual():
					moves_data[MegaBoardNumber-1][BoardNumber-1][CellNumber-1] += 1
					for person_id in games[ctx.channel.id].get_nonplaying_players_set():
						stats_person.setdefault(person_id, copy.deepcopy([[0, 0, 0], [0, 0, 0]]))
						stats_person_guild.setdefault((person_id, ctx.guild.id), copy.deepcopy([[0, 0, 0], [0, 0, 0]]))
						stats_person[person_id][games[ctx.channel.id].isMultiplayer()][0] += 1
						stats_person_guild[(person_id, ctx.guild.id)][games[ctx.channel.id].isMultiplayer()][0] += 1
					for person_id in games[ctx.channel.id].get_playing_players_set():
						stats_person.setdefault(person_id, copy.deepcopy([[0, 0, 0], [0, 0, 0]]))
						stats_person_guild.setdefault((person_id, ctx.guild.id), copy.deepcopy([[0, 0, 0], [0, 0, 0]]))
						stats_person[person_id][games[ctx.channel.id].isMultiplayer()][1] += 1
						stats_person_guild[(person_id, ctx.guild.id)][games[ctx.channel.id].isMultiplayer()][1] += 1
				games.pop(ctx.channel.id)
			elif x == Moved.GameDraw:
				await reply_normal(ctx, ping, "Now, {} has occupied cell ({}, {}, {})".format(games[ctx.channel.id].get_opponent_mention(), MegaBoardNumber, BoardNumber, CellNumber) + '\n' +
											  "Board {} was won by {} :sunglasses:".format(BoardNumber, games[ctx.channel.id].get_opponent_mention()) + '\n' +
											  "MegaBoard #{} was won by {} :sunglasses:".format(MegaBoardNumber, games[ctx.channel.id].get_opponent_mention()) + '\n' +
											  'Wow... that was ANTICLIMACTIC... The Game{}Ended in a DRAW'.format('between {} and {}'.format(games[ctx.channel.id].get_opponent_mention(), games[ctx.channel.id].get_current_mention() if games[ctx.channel.id].isClassic() else ' ')))
				if not games[ctx.channel.id].isCasual():
					moves_data[MegaBoardNumber-1][BoardNumber-1][CellNumber-1] += 1
					for person_id in games[ctx.channel.id].get_all_players():
						stats_person.setdefault(person_id, copy.deepcopy([[0, 0, 0], [0, 0, 0]]))
						stats_person_guild.setdefault((person_id, ctx.guild.id), copy.deepcopy([[0, 0, 0], [0, 0, 0]]))
						stats_person[person_id][games[ctx.channel.id].isMultiplayer()][2] += 1
						stats_person_guild[(person_id, ctx.guild.id)][games[ctx.channel.id].isMultiplayer()][2] += 1
				games.pop(ctx.channel.id)
			elif x == Moved.FirstMove:
				await reply_normal(ctx, ping, "Now, {} has occupied cell ({}, {}, {})".format(games[ctx.channel.id].get_opponent_mention(), MegaBoardNumber, BoardNumber, CellNumber) + '\n' +
											  "Now, it is {}'s turn".format(games[ctx.channel.id].get_current_mention()))
				if not games[ctx.channel.id].isCasual():
					first_moves_data[MegaBoardNumber-1][BoardNumber-1][CellNumber-1] += 1
					moves_data[MegaBoardNumber-1][BoardNumber-1][CellNumber-1] += 1
			else:
				await reply_normal(ctx, ping, "Now, {} has occupied cell ({}, {}, {})".format(games[ctx.channel.id].get_opponent_mention(), MegaBoardNumber, BoardNumber, CellNumber) + '\n' +
											  "Now, it is {}'s turn".format(games[ctx.channel.id].get_current_mention()))
				if not games[ctx.channel.id].isCasual():
					moves_data[MegaBoardNumber-1][BoardNumber-1][CellNumber-1] += 1

@bot.command(aliases=["statistics"], name="stats")
async def stats(ctx, person: typing.Optional[typing.Union[discord.Member, discord.User]]):
	if person is None:
		person = ctx.author
	else:
		stats_person.setdefault(person.id, copy.deepcopy([[0, 0, 0], [0, 0, 0]]))
		stats_person_guild.setdefault((person.id, ctx.guild.id), copy.deepcopy([[0, 0, 0], [0, 0, 0]]))
	if ctx.guild is not None:
		stats_var = stats_person[person.id], stats_person_guild[(person.id, ctx.guild.id)]
		e = discord.Embed(title="(Tic-Tac-Toe)³ Statistics", description="for {}".format(person.mention))
		win_lose_draw = ('Wins', 'Losses', 'Draws')
		in_this_server = ('', 'In this server, ')
		classic_or_team = ('Classic', 'Team')
		for i in range(2):
			for j in range(2):
				for k in range(3):
					e.add_field(name='{} ({}{})'.format(win_lose_draw[k], in_this_server[j], classic_or_team[i]), value=f'`{stats_var[j][i][k]}`')
		await reply_normal(ctx, ping, embed=e)
	else:
		stats_var = stats_person[person.id]
		e = discord.Embed(title="(Tic-Tac-Toe)³ Statistics", description="for {}".format(person.mention))
		win_lose_draw = ('Wins', 'Losses', 'Draws')
		classic_or_team = ('Classic', 'Team')
		for i in range(2):
			for k in range(3):
				e.add_field(name='{} ({})'.format(win_lose_draw[k], classic_or_team[i]), value=f'`{stats_var[i][k]}`')
		await reply_normal(ctx, ping, embed=e)

@bot.group(invoke_without_command=True, case_insensitive=True)
async def join(ctx, person: typing.Optional[discord.Member]):
	try:
		if ctx.channel.id not in games:
			await reply_normal(ctx, ping, "There is no game going on in this channel.")
		elif person is None:
			if len(games[ctx.channel.id].get_nonplaying_players_set()) == len(games[ctx.channel.id].get_playing_players_set()):
				r = rand.randint(0, 1)
				games[int(ctx.channel.id)].add_player(r, ctx.author)
				await reply_normal(ctx, ping, '{} joined team {}'.format(ctx.author.mention, ':x:' if r else ':o:'))
			elif len(games[ctx.channel.id].get_nonplaying_players_set()) < len(games[ctx.channel.id].get_playing_players_set()):
				games[ctx.channel.id].add_player(ctx.author)
				await reply_normal(ctx, ping, '{} joined team {}'.format(ctx.author.mention, ':o:' if games[ctx.channel.id].turn else ':x:'))
			else:
				games[ctx.channel.id].add_player(games[ctx.channel.id].turn, ctx.author)
				await reply_normal(ctx, ping, '{} joined team {}'.format(ctx.author.mention, ':x:' if games[ctx.channel.id].turn else ':o:'))
		else:
			if person in games[ctx.channel.id].get_playing_players_set():
				games[ctx.channel.id].add_player(games[ctx.channel.id].turn, ctx.author)
				await reply_normal(ctx, ping, '{} joined team {}'.format(ctx.author.mention, ':x:' if games[ctx.channel.id].turn else ':o:'))
			elif person in games[ctx.channel.id].get_nonplaying_players_set():
				games[ctx.channel.id].add_player(not(games[ctx.channel.id].turn), ctx.author)
				await reply_normal(ctx, ping, '{} joined team {}'.format(ctx.author.mention, ':o:' if games[ctx.channel.id].turn else ':x:'))
			else:
				await reply_normal(ctx, ping, f"{person.mention} is currently not in a game in this channel.")
	except:
		print_error('command → game::join')


@join.command(name="team")
async def team(ctx, person: typing.Optional[discord.Member], *, team_name: typing.Optional[str]):
	try:
		if ctx.channel.id not in games:
			await reply_normal(ctx, ping, "There is no game going on in this channel.")
		elif person is not None:
			if person in games[ctx.channel.id].get_playing_players_set():
				x = games[ctx.channel.id].add_player_current(ctx.author)
				if x == AddPlayerResult.PlayerAdded:
					await reply_normal(ctx, ping, '{} joined team {}'.format(ctx.author.mention, games[ctx.channel.id].get_current_mention()))
				elif x == AddPlayerResult.PlayerInGiven:
					await reply_normal(ctx, ping, '{}, you were already in team {}'.format(ctx.author.mention, games[ctx.channel.id].get_current_mention()))
				elif x == AddPlayerResult.PlayerInOppGiven:
					await reply_normal(ctx, ping, '{}, you were already in team {}'.format(ctx.author.mention, games[ctx.channel.id].get_opponent_mention()))
				elif x == AddPlayerResult.SinglePlayer:
					await reply_normal(ctx, ping, 'Hey {}! This is a SinglePlayer game...'.format(ctx.author.mention))
			elif person in games[ctx.channel.id].get_nonplaying_players_set():
				x = games[ctx.channel.id].add_player_opponent(ctx.author.id)
				if x == AddPlayerResult.PlayerAdded:
					await reply_normal(ctx, ping, '{} joined team {}'.format(ctx.author.mention, games[ctx.channel.id].get_opponent_mention()))
				elif x == AddPlayerResult.PlayerInGiven:
					await reply_normal(ctx, ping, '{}, you were already in team {}'.format(ctx.author.mention, games[ctx.channel.id].get_opponent_mention()))
				elif x == AddPlayerResult.PlayerInOppGiven:
					await reply_normal(ctx, ping, '{}, you were already in team {}'.format(ctx.author.mention, games[ctx.channel.id].get_current_mention()))
				elif x == AddPlayerResult.SinglePlayer:
					await reply_normal(ctx, ping, 'Hey {}! This is a SinglePlayer game...'.format(ctx.author.mention))
			else:
				await reply_normal(ctx, ping, f"{person.mention} is currently not in a game in this channel.", allowed_mentions=discord.AllowedMentions.none())
		elif team_name is not None and team_name in {'o', '🇴', '🅾️', '⭕', 'x', '❌', '🇽'}:
			if team_name in {'x', '❌', '🇽'}:
				x = games[ctx.channel.id].add_player(True, ctx.author)
				await reply_normal(ctx, ping, f'{ctx.author.mention} joined team :x:')
				if x == AddPlayerResult.PlayerAdded:
					await reply_normal(ctx, ping, '{} joined team :x:'.format(ctx.author.mention))
				elif x == AddPlayerResult.PlayerInGiven:
					await reply_normal(ctx, ping, '{}, you were already in team :x:'.format(ctx.author.mention))
				elif x == AddPlayerResult.PlayerInOppGiven:
					await reply_normal(ctx, ping, '{}, you were already in team :o:'.format(ctx.author.mention))
				elif x == AddPlayerResult.SinglePlayer:
					await reply_normal(ctx, ping, 'Hey {}! This is a SinglePlayer game...'.format(ctx.author.mention))
			else:
				x = games[ctx.channel.id].add_player(False, ctx.author)
				await reply_normal(ctx, ping, f'{ctx.author.mention} joined team :x:')
				if x == AddPlayerResult.PlayerAdded:
					await reply_normal(ctx, ping, '{} joined team :o:'.format(ctx.author.mention))
				elif x == AddPlayerResult.PlayerInGiven:
					await reply_normal(ctx, ping, '{}, you were already in team :o:'.format(ctx.author.mention))
				elif x == AddPlayerResult.PlayerInOppGiven:
					await reply_normal(ctx, ping, '{}, you were already in team :x:'.format(ctx.author.mention))
				elif x == AddPlayerResult.SinglePlayer:
					await reply_normal(ctx, ping, 'Hey {}! This is a SinglePlayer game...'.format(ctx.author.mention))
		else:
			await reply_normal(ctx, ping, 'Invalid Arguments. Please use the help command to know how to use the `join` command')
	except:
		print_error('command → `join team`')

help_embeds = (
	dict(
		discord.Embed(title='help', description='help section for the bot')
		.add_field(name='List of commands (aliases in brackets) [location of usage in square brackets]', value='''\
prefix [server-only, unless specified]:
⠀⠀⠀⠀⠀⠀prefix [both]
⠀⠀⠀⠀⠀⠀prefix add
⠀⠀⠀⠀⠀⠀prefix remove
⠀⠀⠀⠀⠀⠀prefix add-with-space (add-space)
⠀⠀⠀⠀⠀⠀prefix remove-with-space (remove-space)

uptime [both]

ping (change-ping, ping-change, reply-ping, ping-reply) [dm-only]

"slang" commands [both] (have not listed aliases as these generally have a lot of aliases):
⠀⠀⠀⠀⠀⠀hmmmm⠀⠀⠀loool
⠀⠀⠀⠀⠀⠀lolol⠀⠀⠀⠀⠀⠀bruuh
⠀⠀⠀⠀⠀⠀oooof⠀⠀⠀⠀⠀okkkk
⠀⠀⠀⠀⠀⠀okokok⠀⠀⠀⠀hmmmk
⠀⠀⠀⠀⠀⠀stoopid⠀⠀⠀⠀wuuut
⠀⠀⠀⠀⠀⠀ded⠀   ⠀⠀⠀⠀⠀nooooooo
⠀⠀⠀⠀⠀⠀yeeea⠀⠀⠀⠀⠀mwuhaha
⠀⠀⠀⠀⠀⠀lmaoo

"fun" commands
⠀⠀⠀⠀⠀⠀wiggle
⠀⠀⠀⠀⠀⠀multi-line-wiggle (multiline-wiggle, multilinewiggle)
⠀⠀⠀⠀⠀⠀pyramid
⠀⠀⠀⠀⠀⠀maveshi (inside joke)
⠀⠀⠀⠀⠀⠀say

game commands [server-only]:
⠀⠀⠀game starters:
⠀⠀⠀⠀⠀⠀start⠀⠀⠀⠀play⠀⠀   
⠀⠀⠀⠀⠀⠀ttt3⠀ttt^3⠀ttt³
⠀⠀⠀⠀⠀⠀tic-tac-toe-3
⠀⠀⠀⠀⠀⠀tic-tac-toe^3
⠀⠀⠀⠀⠀⠀tic-tac-toe³
⠀⠀⠀other game commands:
⠀⠀⠀⠀⠀⠀stop (end)
⠀⠀⠀⠀⠀⠀view (show)
⠀⠀⠀⠀⠀⠀move
⠀⠀⠀joining commands:
⠀⠀⠀⠀⠀⠀join
⠀⠀⠀⠀⠀⠀join team

stats (statistics) [both]\
''', inline=False)
	.add_field(name='Accessing the different commands\' specific help sections:', value='Please use `<prefix>help <command>`', inline=False)
	.add_field(name='Overall game explanaion:', value='Please use `<prefix>help game`', inline=False)
	.add_field(name='How to read the usages', value='<prefix> means any currently avaliable-in-server prefix, with the space as necessary.\n<alias> means any alias of the command, with the space as necessary.\n[arguments in square brackets are required]\n{arguments in curly braces are optional}', inline=False)
	.to_dict()),
	dict(discord.Embed(title='prefix', description='This command on its own (`<prefix>prefix`) or `<prefix>prefix {page_number}` shows the list of usable prefixes {of given page, where each `page` has 8 prefixes of both kinds}, separated along whether or not you need to add a space after the prefix for it to count.\nyou need the `Manage Server` or `Administrator` permission to use any of the prefix-changing subcommands:')
	.add_field(name='subcommand 1: `<prefix>prefix add`', value='usage: `<prefix>prefix add [new prefix to be added]`\nadds given prefix if already not an available prefix. length of added prefix must be less than 30.', inline=False)
	.add_field(name='subcommand 2: `<prefix>prefix add-with-space`', value='usage: `<prefix>prefix add-with-space [new prefix to be added]` - OR - `<prefix>prefix add-space [new prefix to be added]`\nadds given prefix if already not an available prefix. length of added prefix must be less than 30.\nadds the prefix such that you *need* to use a space after the prefix.', inline=False)
	.add_field(name='subcommand 3: `<prefix>prefix add`', value='usage: `<prefix>prefix remove [old prefix to be deleted]`\nremoves given prefix if already an available prefix.', inline=False)
	.add_field(name='subcommand 4: `<prefix>prefix remove-with-space`', value='usage: `<prefix>prefix remove-with-space [old prefix to be removed]` - OR - `<prefix>prefix remove-space`\nremoves given prefix if already an available prefix. removes the prefix which was added from `<prefix>prefix add-with-space.`', inline=False)
	.to_dict()),
	dict(discord.Embed(title='ping', description='Turns off/on reply pings\nonly available in the bot\'s DM, so please do not bother trying to use it in a server.')
	.add_field(name='Aliases:', value="'ping', 'change-ping', 'ping-change', 'reply-ping', 'ping-reply'")
	.to_dict()),
	dict(discord.Embed(title='uptime', description='Tells when the bot was started, and how long it has been running for!\nusage: `<prefix>uptime`').to_dict()),
	dict(discord.Embed(title='start', description='''\
Starts the game!
usage:
`<prefix><command> [other non-bot user you want to play with] {flags}`\
''')
	.add_field(name='Flags:', value='''\
Casual(Friendly) Game: c, f
Ranked Game: r

Joinable(Team/Group) Game: j, t, g
Personal(Singleplayer) Game: p, s

utmost two flags, which are of different types, are allowed.
eg. `jp` is not allowed, `cf` is not, `jc` is allowed etc.
Case, Order do not matter. Puncuation are removed and Unicode Characters are simplified into ascii before comparison.\
''', inline=False)
	.add_field(name='Aliases:', value="'start', 'play', 'ttt3', 'ttt^3', 'ttt³', 'tic-tac-toe-3', 'tic-tac-toe^3', 'tic-tac-toe³'", inline=False)
	.to_dict()),
	dict(discord.Embed(title='stop (end)', description='''\
Lets you end the game.
you need to be a player of the game to be able to end it.
usage: `<prefix>end`/`<prefix>stop`\
''').to_dict()),
	dict(discord.Embed(title='view (show)', description='''\
Shows either a section, or the whole, of the game.
usage: 
1. `<prefix>show`/`<prefix>show {full|full board}`
2. `<prefix>show [MegaBoardNumber]`
3. `<prefix>show [MegaBoardNumber] [BoardNumber]`

1. Shows the whole board. You can configure whether or not you want the cells to be visible.
2. Shows the state of the given MegaBoard
3. Shows the state of the given Board\
''').to_dict()),
	dict(discord.Embed(title='move', description='''\
The main deal. The command which lets you make a move.
usage: `<prefix>move [MegaBoardNumber] [BoardNumber] [CellNumber]
Only allowed if you are in the playing set. (It says if you aren't in the set though)
MegaBoardNumber, BoardNumber and CellNumber are explained in the game explanation.\
''').to_dict()),
	dict(discord.Embed(title='join', description='''\
Lets you join a multiplayer game going on in the channel!
Caveats: game in channel **must** be multiplayer
usage: `<prefix>join {person whose team you want to join}`
If you are not in a team, it will add you to either:
⠀⠀⠀1. The team the person who you have given is in (if you have given a person)
⠀⠀⠀2. The team with lower number of people
⠀⠀⠀3. if number of people in each team is same, and no person is given, you are added to a random team.\
''').to_dict()),
	dict(discord.Embed(title='stats', description='''\
Shows the stats of a person

Details shown:
⠀⠀⠀Number of games (classic, multiplayer) won, lost, drawn
⠀⠀⠀Number of games (classic, multiplayer) won, lost, drawn, in the current server

usage: `<prefix>stats {person}`
If no person is given, defaults to yourself.\
''').to_dict()),
	dict(discord.Embed(title='Explaining the game', description='''\
The game is based on [Tic-Tac-Toe Ultimate, aka. (tic-tac-toe)²](https://en.wikipedia.org/wiki/Ultimate_tic-tac-toe)
but does not contain the confusing local board concept.
Also, this is scaled up another factor, leading to the name (Tic-Tac-Toe)³.

This game is based on MegaBoardNumber, BoardNumber and CellNumber, which follow the following pattern:
:one::two::three:
:four::five::six:
:seven::eight::nine:

Numbers, when required, will always come in the "Most significant bit first" manner

A picture of the
''').to_dict())
)

slang_cmds_set = set(slang_cmds_list)
triggers = (
	frozenset({'prefix', 'prefixadd', 'prefixremove', 'prefixaddwithspace', 'prefixaddspace', 'prefixremovewithspace', 'prefixremovespace'}),
	frozenset({'ping', 'changeping', 'pingchange', 'replyping', 'pingreply'}),
	frozenset({'uptime'}),
	frozenset({'start', 'play', 'ttt3', 'ttt^3', 'ttt³', 'tic-tac-toe-3', 'tic-tac-toe^3', 'tic-tac-toe³'}),
	frozenset({'stop', 'end'}),
	frozenset({'view', 'show'}),
	frozenset({'move'}),
	frozenset({'join', 'jointeam'}),
	frozenset({'stats', 'statistics'}),
)

def make_help_embed(embed_index, author_colour) -> discord.Embed:
	embed_base = help_embeds[0].copy()
	embed_base['colour'] = discord.Colour.random() if rand.randint(0, 1) else author_colour
	return discord.Embed.from_dict(embed_base)

@bot.group(name='help', rest_is_raw=True)
async def help(ctx, *, cmd: str):
	cmd = cmd.replace(' ', '')
	clean_name = str(get_nopunct_str(get_nouni_str(cmd)))
	if clean_name in triggers[0]:
		await reply_normal(ctx, ping, embed=make_help_embed(1, ctx.author.colour))
	elif clean_name in triggers[1]:
		await reply_normal(ctx, ping, embed=make_help_embed(2, ctx.author.colour))
	elif clean_name == triggers[2]:
		await reply_normal(ctx, ping, embed=make_help_embed(3, ctx.author.colour))
	elif clean_name in slang_cmds_set:
		for s, e in slang_indiv_list:
			if clean_name in s:
				await reply_normal(ctx, ping, embed=e)
	elif cmd in triggers[3]:
		await reply_normal(ctx, ping, embed=make_help_embed(4, ctx.author.colour))
	elif clean_name in triggers[4]:
		await reply_normal(ctx, ping, embed=make_help_embed(5, ctx.author.colour))
	elif clean_name in triggers[5]:
		await reply_normal(ctx, ping, embed=make_help_embed(6, ctx.author.colour))
	elif clean_name in triggers[6]:
		await reply_normal(ctx, ping, embed=make_help_embed(7, ctx.author.colour))
	elif clean_name in triggers[7]:
		await reply_normal(ctx, ping, embed=make_help_embed(8, ctx.author.colour))
	elif clean_name in triggers[8]:
		await reply_normal(ctx, ping, embed=make_help_embed(9, ctx.author.colour))
	else:
		await reply_normal(ctx, ping, embed=make_help_embed(0, ctx.author.colour))

@bot.event
async def on_message(message):
	if message.content in ["<@{}>".format(bot.user.id), "<@!{}>".format(bot.user.id)]:
		embed_dict = {}
		if message.guild is not None:
			embed_dict = {'title': 'Server Prefixes:', 'description': 'Prefixes are of two kinds: those ending in a space and those which don\'t.', 'fields': get_prefix_page(message.guild.id, 1), 'colour': (discord.Colour.random() if rand.randint(0,1) == 1 else message.author.colour)}
		else:
			embed_dict = {'title': 'Prefix in DM\'s', 'description': 'Prefixes are of two kinds: those ending in a space and those which don\'t.', 'fields': [{"name": "WARNING:", "value": "THIS IS IN A DM AND YOU CANNOT ADD/REMOVE PREFIXES", "inline": False}, {"name": "Prefixes Without Space at the End", "value": "<@808252541468934187>\nt/\nT/", "inline": False}, {"name": "Prefixes With Space at the End", "value": "<@808252541468934187>", "inline": False}], 'colour': discord.Colour.random()}
		await reply_normal(message, ping, embed=discord.Embed.from_dict(embed_dict))
	else:
		await bot.process_commands(message)

@bot.event
async def on_command_error(ctx, error):
	if isinstance(error, discord.ext.commands.errors.PrivateMessageOnly):
		await reply_normal(ctx, ping, "Hey! 'ping' is a DM-only command. Please use it in the bot's DM.")
	elif isinstance(error, discord.ext.commands.errors.NoPrivateMessage):
		await reply_normal(ctx, ping, "Hey! `{}` is a Server-only command. Please do not use it in the bot's DM.".format(ctx.command.qualified_name))
	elif isinstance(error, discord.ext.commands.errors.CommandNotFound):
		await reply_normal(ctx, ping, "Hey! {} not a command name...".format(error.args[0][8:-10]))
	else:
		print_error('command → ' + ctx.command.name, error=error)

def main():
	main_base(globals(), {
		'prefixes.txt': prefixes,				'prefixes-nospace.txt': prefixes_nonspace,
		'prefixes-space.txt': prefixes_spaced,	'person-ping.txt': ping,
		'person-stats.txt': stats_person,		'person-guild-stats.txt': stats_person_guild,
		'moves-data.txt': moves_data,			'first-moves-data.txt': first_moves_data
	})
	bot.run("<TOKEN>")

if __name__ == '__main__':
	main()