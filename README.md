# SETUP
- create a .asmbl file in the same folder as assembler.py
- set .asmbl to be exectued in line 16

# HOW TO SYNTAX:
- / after each command & ; after each register, value or adress (arg)
- space between commands & args and args & args
- put a # before every value and nothing before mem locs or registers
- write code in a .asmbl file and change the file in assembler.py to make it work

# HOW TO MAKE YOUR OWN LANGUAGE:
- under executeLine() add commands to the match case statement
- to read a line use lc.readline()
- to write to a line use replaceline()
- to parse & tokenise a line use tokeniseLine()
- to find if the argument is a value, memory location or register use checkType() (Note: target is 0 for value, 1 for mem loc & 2 for registers)
- to check if the number of args is correct use checkArgs()
- to check if a string is a value or not use checkForVal()
- add registers to the dict in line 3 to make more registers