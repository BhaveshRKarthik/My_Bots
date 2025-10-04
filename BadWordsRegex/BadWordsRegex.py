import re as regex
import discord
import discord.ext.commands
from AuxFunctions_For_Bots import	(	
										get_nopunct_str,	get_nouni_str, 
										print_error,		send_normal
									)
import copy
import os
import asyncio
non_alnum_one_min = '([^0-9a-z!:]|^|$)'
non_alnum_zero_min = '[^0-9a-z]*?'

bot_name_1l =	 't' if os.getcwd() == 'C:\\Users\\bhave\\Documents\\Visual Studio 2019 Community\\Projects\\MY_BOTS\\(Tic-Tac-Toe)³' \
			else 'u' if os.getcwd() == 'C:\\Users\\bhave\\Documents\\Visual Studio 2019 Community\\Projects\\MY_BOTS\\UT_BOT' \
			else 'o'

if bot_name_1l == 'o':
	nonallowedwordsregextuple0 = []
	nonallowedwordsregextuple1 = []
else:
	nonallowedwordsregextuple = []

def get_tuple(_server_for_OP: int = None):
	if _server_for_OP is not None:
		return nonallowedwordsregextuple0 if _server_for_OP == 0 else nonallowedwordsregextuple1
	else:
	   return nonallowedwordsregextuple

regex_general_file = 'BadWordsGeneral.txt' if bot_name_1l == 'u' else ('BadWordsGeneralN.txt', 'BadWordsGeneralL.txt')
regex_raw_file     = 'BadWordsRaw.txt'     if bot_name_1l == 'u' else ('BadWordsRawN.txt',     'BadWordsRawL.txt')

def add_bad_word(*regex_letters, anywhere: bool = False, censorable_positions: tuple[bool] = None, allow_censor: bool = True, bad_word_name: str = None, size: float = None, _server_for_OP: int = None, _no_sort: bool = False):
	if not all(isinstance(r, str) for r in regex_letters):
		raise TypeError('all elements of regex_letters **must** be strings.')
	censorable_positions = censorable_positions if censorable_positions is not None else (allow_censor,) * len(regex_letters)
	size = size if size is not None else len(regex_letters)
	total = sum(censorable_positions[i] for i in range(len(regex_letters)))
	bad_word_name = bad_word_name if bad_word_name is not None else ''.join(regex_letters)
	i = 0
	poslist = [-1] * len(regex_letters)
	for j in range(len(regex_letters)):
		if censorable_positions[j]:
			poslist[j] = i
			i += 1
	l = get_tuple(_server_for_OP)
	if allow_censor:
		for i in range((1 << total) - 1 if (censorable_positions == ((True,) * len(regex_letters))) else (1 << total)):
			s = (non_alnum_zero_min.join(['[^0-9a-z+<>\[\]{}()~=_,!`^ ]' if poslist[j] != -1 and i & (1 << poslist[j]) else regex_letters[j] for j in range(len(regex_letters))]))
			l.append(('"' + bad_word_name + '"' if not i else  '"' + bad_word_name + '" [partially censored]', regex.compile(s if anywhere else non_alnum_one_min + s + non_alnum_one_min), size))
			if not _no_sort:
				l.sort(key=lambda x: -x[2])
	else:
		s = (non_alnum_zero_min.join(regex_letters))
		l.append(('"' + bad_word_name + '"', regex.compile(s if anywhere else non_alnum_one_min + s + non_alnum_one_min), size))

def add_bad_word_permanent(*regex_letters, anywhere: bool = False, censorable_positions: tuple = None, allow_censor: bool = True, bad_word_name: str = None, size: float = None, _server_for_OP: int = None):
	add_bad_word(*regex_letters, anywhere=anywhere, censorable_positions=censorable_positions, allow_censor=allow_censor, bad_word_name=bad_word_name, size=size, _server_for_OP=_server_for_OP)
	if _server_for_OP is not None:
		file = regex_general_file[_server_for_OP]
	else:
		file = str(regex_general_file)
	with open(file, 'a', encoding='utf-8') as f:
		f.write(repr((regex_letters, {'anywhere':anywhere, 'censorable_positions':censorable_positions, 'allow_censor':allow_censor, 'bad_word_name':bad_word_name, 'size': size})))
		f.write('\n')

def add_bad_word_nocustom(word, with_censor):
	add_bad_word(*word, allow_censor=with_censor)

def add_bad_word_nocustom_permanent(word, with_censor, _server_for_OP=None):
	add_bad_word_permanent(*word, allow_censor=with_censor, _server_for_OP=_server_for_OP)

def add_raw_regex(s: str, bad_word_name: str, size: float, _server_for_OP: int = None, _no_sort: bool = False):
	get_tuple(_server_for_OP).append((bad_word_name, regex.compile(s), size))
	if not _no_sort:
		get_tuple(_server_for_OP).sort(key=lambda x: -x[2])

def add_raw_regex_permanent(s: str, bad_word_name: str, size: float, _server_for_OP: int = None):
	add_raw_regex(s, bad_word_name, size)
	if _server_for_OP is not None:
		file = regex_general_file[_server_for_OP]
	else:
		file = str(regex_general_file)
	with open(file, 'a', encoding='utf-8') as f:
		f.write(repr((s, bad_word_name, size)))
		f.write('\n')

if bot_name_1l == 'u':
	with open(regex_general_file, 'r', encoding='utf-8') as f:
		for line in f:
			x = eval(line)
			add_bad_word(*(x[0]), **(x[1]), _no_sort=True)
	with open(regex_raw_file, 'r', encoding='utf-8') as f:
		for line in f:
			add_raw_regex(*(eval(line)), _no_sort=True)
	get_tuple().sort(key=lambda x: -x[2])
else:
	for idx in range(len(regex_general_file)):
		with open(regex_general_file[idx], 'r', encoding='utf-8') as f:
			for line in f:
				x = eval(line)
				add_bad_word(*(x[0]), **(x[1]), _server_for_OP=idx, _no_sort=True)
		with open(regex_raw_file[idx], 'r', encoding='utf-8') as f:
			for line in f:
				add_raw_regex(*(eval(line)), _server_for_OP=idx, _no_sort=True)
		get_tuple(idx).sort(key=lambda x: -x[2])

async def mod_remove_message(bad_word_containing_content: str, bad_word_name: str, bad_word_location_name: str, original_routine_name: str, message: discord.Message, bot_logs_channel: discord.TextChannel):
	try:
		e = discord.Embed(title='Bad word found in {}: {}, content of message attached.'.format(bad_word_location_name, bad_word_name), description=bad_word_containing_content)
		e.set_author(name=message.author.name, icon_url=message.author.avatar_url)
		with open('swearers getting exposed.txt', 'a') as f:
			f.write(repr(e.to_dict()))
			f.write('\n')
		asyncio.gather(
			send_normal(message.channel, f"Message from {message.author.mention} was deleted in {message.channel.mention} because it contained a bad word - ||{bad_word_name}||", delete_after=10.0),
			send_normal(bot_logs_channel, embed=e),
			message.delete()
		)
	except:
		print_error(original_routine_name + ' → message_moderation_routine → mod_remove_message')

mod_channel_map = {
	802619856796516353: 852434233900924958,
	798800852021280770: 798883998012276746,
	791511560387952670: 837719848330330192,
	#811114782253514763: 872491728173662308, 
	851710678405349386: 893760890703314985
}

async def message_mod_check(message: discord.Message, original_routine_name: str, bot: discord.ext.commands.Bot) -> bool:
	if  message.guild is None \
		or message.guild.id not in mod_channel_map.keys() \
		or message.channel.id in mod_channel_map.values() \
		or message.channel.id == 862635920623665252 \
		or message.author.id == bot.user.id\
		or isinstance(message.author, discord.Member) and 804566923097669652 in map(lambda x: x.id, message.author.roles)\
		or (message.guild.id == 791511560387952670 and message.channel.name == 'talks'):
		return False
	if bot_name_1l != 'u':
		_server_for_OP = int(message.guild.id != 802619856796516353)
	else:
		_server_for_OP = None
	content = str(get_nouni_str(message.content)).replace('\n', ' ')
	bot_logs_channel = bot.get_channel(mod_channel_map[message.guild.id])
	message_rich_embeds = [dict(embed.to_dict()) for embed in message.embeds if embed.type == "rich"]
	message_rich_embeds_nounidel = copy.deepcopy(message_rich_embeds)
	for embed in message_rich_embeds:
		embed.setdefault('footer', {'text': ''})
		embed.setdefault('fields', list[dict]([]))
		embed['description'] = get_nouni_str(embed.get('description', ''))
		embed['title'] = get_nouni_str(embed.get('title', ''))
		embed['footer']['text'] = get_nouni_str(embed['footer']['text'])
		for field in embed['fields']:
			field['name'] = get_nouni_str(field.get('name', ''))
			field['value'] = get_nouni_str(field.get('value', ''))
	message_rich_embeds_both = list(zip(message_rich_embeds, message_rich_embeds_nounidel))
	for embednouni, embeduni in message_rich_embeds_both:
		embednouni['fields'] = list(zip(embednouni['fields'], embednouni['fields']))
	for name, pattern, _ in get_tuple(_server_for_OP):
		if pattern.search(content):
			if message.author.id == 270904126974590976 and "What type of meme do you want to post?" in message.content:
				return False
			await mod_remove_message(message.content, name, 'message', original_routine_name, message, bot_logs_channel)
			return True
		elif message.author.id != 270904126974590976:
			for embed, uni_embed in message_rich_embeds_both:
				if pattern.search(embed['description']):
					await mod_remove_message(uni_embed['description'], name, 'embed description', original_routine_name, message, bot_logs_channel)
					return True
				elif pattern.search(embed['title']):
					await mod_remove_message(uni_embed['title'], name, 'embed title', original_routine_name, message, bot_logs_channel)
					return True
				elif pattern.search(embed['footer']['text']):
					await mod_remove_message(uni_embed['footer']['text'], name, 'embed footer', original_routine_name, message, bot_logs_channel)
					return True
				else:
					for field, fielduni in embed['fields']:
						if pattern.search(field['value']):
							await mod_remove_message(fielduni['value'], name, 'embed field value', original_routine_name, message, bot_logs_channel)
							return True	
						elif pattern.search(field['name']):
							await mod_remove_message(fielduni['name'], name, 'embed field name', original_routine_name, message, bot_logs_channel)
							return True	
	return False
'''
import asyncio
async def x():
	await asyncio.gather((await bot.fetch_user(852631984786112572)).send(embed=discord.Embed(title="User Reported:", description=content).set_author(url=ctx.author.avatar_url, name=(ctx.author.name if not hasattr(ctx.author, 'nick') else (ctx.author.nick or ctx.author.name)))), ctx.send(embed=discord.Embed(title='📨 *Report Submitted* 📨', description=f'Report Submitted By {ctx.author.name} To 🌙 ﾒ Casty#3850 ')))
'''