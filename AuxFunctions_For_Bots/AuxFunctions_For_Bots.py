'''
buncha stuff to help ye out!

1. error_code_69, exec_code_69
2. get_nopunct_str, get_nouni_str
3. print_new_cmd_line
4. print_error_cmd_line
5. print_error
6. print_perms
7. getvar
8. reply_to_what_person_replies_to
9. reply_normal
10. send_normal
'''

import discord
import discord.ext.commands
import typing
import traceback
import unidecode
import os
import datetime
import asyncio

temp = {}

exec("""\
from _sitebuiltins import Quitter
error_code_69 = Quitter('error_code_69', 'Ctrl-Z plus Return')
class _SuperQuitter:
	def __repr__(self):
		error_code_69()

exec_code_69 = _SuperQuitter()\
""", temp)

error_code_69 = temp['error_code_69']
exec_code_69 = temp['exec_code_69']

del temp

nopunct_trans_table = str.maketrans({chr(i): '' for i in range(128) if i not in range(48, 58) and i not in range(65, 91) and i not in range(97, 123)})
regional_indicator_trans = str.maketrans({chr(i + 127462): chr(0x61+i) for i in range(26)})

def get_nopunct_str(input: str) -> str:
	return unidecode.unidecode(input).translate(nopunct_trans_table).lower()

def get_nouni_str(input: str) -> str:
	return unidecode.unidecode(input.translate(regional_indicator_trans)).lower()

perms_attributes = ('add_reactions', 'administrator', 'attach_files', 'ban_members', 'change_nickname', 'connect', 'create_instant_invite', 'deafen_members', 'embed_links', 'external_emojis', 'kick_members', 'manage_channels', 'manage_emojis', 'manage_guild', 'manage_messages', 'manage_permissions', 'manage_roles', 'manage_webhooks', 'mention_everyone', 'move_members', 'mute_members', 'priority_speaker', 'read_message_history', 'read_messages', 'send_messages', 'send_tts_messages', 'speak', 'stream', 'use_external_emojis', 'use_voice_activation', 'view_audit_log', 'view_channel', 'view_guild_insights')
perms_names = {True: '√', False: '×', None: '/'}

def print_new_cmd_line(*args, sep=' '):
	with open('new-cmd-line-file.py', 'w', encoding='utf-8') as f:
		f.write('print(')
		f.write(repr(sep.join([str(x) for x in args])))
		f.write(')\n_ = input()')
	os.system('start python new-cmd-line-file.py')

base_banner = '''\
                                     ╭ ╺━┳━╸ ╺━┳━╸ ╺━┳━╸ ╮Ʒ      ┌─╮   ┏━━┓  ╺━┳━╸
                                     │   ┃  ━  ┃  ━  ┃   │ ━━━━━ ┢━┵╮  ┃  ┃    ┃  
                                     ╰   ╹     ╹     ╹   ╯       ┗━━┙  ┗━━┛    ╹\
''' if os.getcwd() == 'C:\\Users\\bhave\\Documents\\Visual Studio 2019 Community\\Projects\\MY_BOTS\\(Tic-Tac-Toe)³' else '''\
                                           ╻  ╻  ╺━┳━╸     ┌─╮   ┏━━┓  ╺━┳━╸
                                           ┃  ┃    ┃  ━━━━ ┢━┵╮  ┃  ┃    ┃
                                           ┗━━┛    ╹       ┗━━┙  ┗━━┛    ╹\
'''  if os.getcwd() == 'C:\\Users\\bhave\\Documents\\Visual Studio 2019 Community\\Projects\\MY_BOTS\\UT_BOT' else '''\
                                           ┏━━╸  ┏┓┏┓      ┌─╮   ┏━━┓  ╺━┳━╸
                                           ┃╺━┓  ┃┗┛┃ ━━━━ ┢━┵╮  ┃  ┃    ┃
                                           ┗━━┛  ╹  ╹      ┗━━┙  ┗━━┛    ╹\
'''

banner = '''\
-----------------------------------------------------------------------------------------------------------------------
                                     ╭ ╺━┳━╸ ╺━┳━╸ ╺━┳━╸ ╮Ʒ      ┌─╮   ┏━━┓  ╺━┳━╸
                                     │   ┃  ━  ┃  ━  ┃   │ ━━━━━ ┢━┵╮  ┃  ┃    ┃  
                                     ╰   ╹     ╹     ╹   ╯       ┗━━┙  ┗━━┛    ╹  
-----------------------------------------------------------------------------------------------------------------------
                             This console is reserved for the "interactive" bot interface.
                                           Errors come in separate consoles.
-----------------------------------------------------------------------------------------------------------------------\
''' if os.getcwd() == 'C:\\Users\\bhave\\Documents\\Visual Studio 2019 Community\\Projects\\MY_BOTS\\(Tic-Tac-Toe)³' else '''\
-----------------------------------------------------------------------------------------------------------------------
                                           ╻  ╻  ╺━┳━╸     ┌─╮   ┏━━┓  ╺━┳━╸
                                           ┃  ┃    ┃  ━━━━ ┢━┵╮  ┃  ┃    ┃
                                           ┗━━┛    ╹       ┗━━┙  ┗━━┛    ╹
-----------------------------------------------------------------------------------------------------------------------
                             This console is reserved for the "interactive" bot interface.
                            Errors and `message_count_loop` logs come in separate consoles.
-----------------------------------------------------------------------------------------------------------------------\
''' if os.getcwd() == 'C:\\Users\\bhave\\Documents\\Visual Studio 2019 Community\\Projects\\MY_BOTS\\UT_BOT' else '''\
-----------------------------------------------------------------------------------------------------------------------
                                           ┏━━╸  ┏┓┏┓      ┌─╮   ┏━━┓  ╺━┳━╸
                                           ┃╺━┓  ┃┗┛┃ ━━━━ ┢━┵╮  ┃  ┃    ┃
                                           ┗━━┛  ╹  ╹      ┗━━┙  ┗━━┛    ╹
-----------------------------------------------------------------------------------------------------------------------
                             This console is reserved for the "interactive" bot interface.
                                           Errors come in separate consoles.
-----------------------------------------------------------------------------------------------------------------------'''

banner_line = '-----------------------------------------------------------------------------------------------------------------------'

error_cmd_start = base_banner + '\n' + banner_line + '\n'
error_cmd_end = '\n' + banner_line + '\n'

def print_error_cmd_line(*args, sep=' '):
	with open(r'C:\Users\bhave\Documents\Visual Studio 2019 Community\Projects\MY_BOTS\Error_Console\pipe-file-exception.txt', 'a', encoding='utf-8') as f:
		f.write(error_cmd_start)
		f.write(sep.join([str(x) for x in args]))
		f.write(error_cmd_end)

def print_error(location: str, error=None):
	if error is None:
		print_error_cmd_line("Ignoring exception in " + location + ":", traceback.format_exc(), 'at:' + str(datetime.datetime.now()), sep='\n')
	else:
		print_error_cmd_line("Ignoring exception in " + location + ":", ''.join(traceback.format_exception(type(error), error, error.__traceback__)), 'at:' + str(datetime.datetime.now()), sep='\n')

def print_message_error(location: str, message_content: str):
	print_error_cmd_line(f'Ignoring exception in {location} → message: "{message_content}":', traceback.format_exc(), f'at: {datetime.datetime.now()!s}', sep='\n')

def print_perms(perm: discord.Permissions, *, to_print: bool = False, new_cmd_line: bool = True, name: str = 'perm', sep: str = '\n'):
	s = sep.join(['{0}.{1}: {2}'.format(name, attr, perms_names[getattr(perm, attr)]) for attr in perms_attributes])
	if not to_print:
		return s
	elif new_cmd_line:
		print_new_cmd_line(s)
	else:
		print(s + '\n')

def getvar(file_str: str, default_val):
	try:
		with open(file_str, 'r') as f:
			s = f.read()
			t = type(default_val)
			if s != "":
				return t(eval(s))
			else:
				with open(file_str, 'w') as fout:
					fout.write(repr(default_val))
					return default_val
	except:
		with open(file_str, 'w') as fout:
			fout.write(repr(default_val))
			return default_val

async def reply_to_what_person_replies_to(ctx, ping_dict: dict, content: str = None, **kwargs):
	if isinstance(ctx, discord.Message):
		msg = ctx
	elif isinstance(ctx, discord.ext.commands.Context):
		msg = ctx.message

	ref = msg.reference
	if isinstance(ref, discord.MessageReference):
		refres = ref.resolved
		if isinstance(refres, discord.Message):
			return await reply_normal(refres, ping_dict, content, **kwargs)
		else:
			return await reply_normal(ctx, ping_dict, content, **kwargs)
	else:
		return await reply_normal(ctx, ping_dict, content, **kwargs)

async def reply_normal(ctx, ping_dict: dict, content: str = None, **kwargs):
	if ctx.guild is not None:
		if not ctx.guild.me.permissions_in(ctx.channel).send_messages:
			channel = ctx if isinstance(ctx, discord.TextChannel) else ctx.channel
			print_error_cmd_line('Doesn\'t have "Send Messages" permission in server:', ctx.guild.name, 'with ID:', ctx.guild.id, "channel:", channel.id, 'with name:', channel.name)
			return
	kwargs.setdefault('mention_author', ping_dict.get(ctx.author.id, True))
	try:
		sent_message = await ctx.reply(content, **kwargs)
		return sent_message
	except:
		if content is not None:
			print_message_error('reply_normal', content)
		else:
			print_error('reply_normal → embed')

async def send_normal(ctx, content: str = None, **kwargs) -> typing.Optional[discord.Message]:
	if isinstance(ctx, discord.TextChannel):
		if not ctx.permissions_for(ctx.guild.me).send_messages:
			channel = ctx if isinstance(ctx, discord.TextChannel) else ctx.channel
			print_error_cmd_line('Doesn\'t have "Send Messages" permission in server:', ctx.guild.name, 'with ID:', ctx.guild.id, "channel:", channel.id, 'with name:', channel.name)
			return
	elif isinstance(ctx, discord.ext.commands.Context):
		if not ctx.channel.permissions_for(ctx.me).send_messages:
			if ctx.guild is not None:
				print_error_cmd_line('Doesn\'t have "Send Messages" permission in server:', ctx.guild.name, 'with ID:', ctx.guild.id, 'in channel', ctx.name)
				return
	try:
		msg = await ctx.send(content, **kwargs)
		return msg
	except:
		if content is not None:
			print_message_error('send_normal', content)
		else:
			print_error("send_normal → embed")

async def send_and_delete(ctx, content: str = None, **kwargs):
	if isinstance(ctx, discord.Message):
		message, channel = ctx, ctx.channel
	elif isinstance(ctx, discord.ext.commands.Context):
		message, channel = ctx.message, ctx.channel
	elif isinstance(ctx, discord.TextChannel):
		channel = ctx
		raise ValueError("'ctx' parameter must be of type either `discord.ext.commands.Context` or `discord.Message`")
	else:
		raise ValueError("'ctx' parameter must be of type either `discord.ext.commands.Context` or `discord.Message`")
	return (await asyncio.gather(send_normal(channel, content, **kwargs), message.delete(), return_exceptions=True))

import aioconsole

def main_base(globals_: dict, save_vars: dict):
	asyncio.ensure_future(aioconsole.interact(banner=banner, locals=globals_))
	with open('PID.txt', 'w') as f:
		f.write(str(os.getpid()))
	def resetvars():
		for filename, variable in save_vars.items():
			with open(filename, 'w', encoding='utf-8') as f:
				f.write(repr(variable))		
		print('Cleaned up variable into `.txt` files.')
		for varname in globals_.copy():
			del globals_[varname]
		for varname in globals().copy():
			del globals()[varname]
		for varname in locals().copy():
			del locals()[varname]
	exec('''\
async def killer():
	await asyncio.sleep(5)
	while 1:
		await asyncio.sleep(1)
		ret = False
		with open(r'C:\\Users\\bhave\\Documents\\Visual Studio 2019 Community\\Projects\\MY_BOTS\\Error_Console\\to-kill.txt', 'r') as f:
			if f.read() == '1':
				resetvars()
				ret = True
		if ret:
			break
	os._exit(0)
asyncio.ensure_future(killer())\
''', {'asyncio': asyncio, 'os': os, 'resetvars': resetvars})