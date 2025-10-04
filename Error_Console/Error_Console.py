with open('pipe-file-exception.txt', 'w', encoding='utf-8'):
	pass
with open('to-kill.txt', 'w', encoding='utf-8'):
	pass

new = ''
old = ''

print('''\
-----------------------------------------------------------------------------------------------------------------------
                                              ┌─╮   ┏━━┓  ╺━┳━╸     ╻   ╻
                                              ┢━┵╮  ┃  ┃    ┃  ━━━━ ┣━━━┫
                                              ┗━━┙  ┗━━┛    ╹       ╹   ╹
-----------------------------------------------------------------------------------------------------------------------
                                        This console is reserved for Error logs                                        
                      `letter_count_loop` and/or "interactive" console come in separate consoles.
-----------------------------------------------------------------------------------------------------------------------''')

exec('''\
import signal

def SIGINT(signum, frame):
	with open('to-kill.txt', 'w', encoding='utf-8') as f:
		f.write('1')
	print('KeyboardInterrupt')
	from time import sleep
	import os
	sleep(3)
	signal.default_int_handler(signum, frame)

signal.signal(signal.SIGINT, SIGINT)''')

while 1:
	try:
		with open('pipe-file-exception.txt', 'r', encoding='utf-8') as f:
			new = str(f.read())
		if old != new:
			print(new[len(old):], end='')
			old = new
	except KeyboardInterrupt:
		break