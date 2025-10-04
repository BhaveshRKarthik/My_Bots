new = ''
old = ''

with open('pipe-file-exception.txt', 'w', encoding='utf-8') as w:
	pass

print('''\
-----------------------------------------------------------------------------------------------------------------------
                                                           ─╮                                                          
                                     ╭                   ╮ ─┤                                                          
                                     │ ━━┳━━ ━━┳━━ ━━┳━━ │ ─╯    ┌─╮   ┏━━┓  ━━┳━━                                     
                                     │   ┃  ━  ┃  ━  ┃   │ ━━━━━ ┢━┵╮  ┃  ┃    ┃                                       
                                     │   ┃     ┃     ┃   │       ┗━━┙  ┗━━┛    ┃                                       
                                     ╰                   ╯                                                             
-----------------------------------------------------------------------------------------------------------------------
                                        This console is reserved for Error logs
                                    "Interactive" console come in separate consoles
-----------------------------------------------------------------------------------------------------------------------''')
while 1:
	with open('pipe-file-exception.txt', 'r', encoding='utf-8') as f:
		new = str(f.read())
	if old != new:
		print(new[len(old):], end='')
		old = new
