import linecache as lc
from time import sleep
registers = {
    "acc" : 0,
    "ix" : 0
    }

comp = False
pc = 0

do_next = True
do_exit = False

debug = False #Enable for output of pc, registers["acc"] & registers["ix"] after each command

filename = "mult.asmbl" #Edit this filename to change the file involved

#Values : 0
#Memory locs : 1
#Registers : 2

def replace_line(file_name, line_num, text):
    lines = open(file_name, 'r').readlines()
    lines[line_num - 1] = text + "\n"
    out = open(file_name, 'w')
    out.writelines(lines)
    out.close()

class tokenClass:
    def __init__(self, command, args, line):
        self.command = command
        self.args = args
        self.line = line

def findChar(char, line_str, count):
    curr = line_str[count]
    out = ""
    while curr != char and count <= len(line_str):
        out += line_str[count]
        count += 1
        curr = line_str[count]
    return out, count

def tokeniseLine(line : str, line_num):
    command, count = findChar('/', line, 0)
    args = []
    count += 2
    while count < len(line):
        if line[count] == "#":
            if len(line) < 1:
                break
            nxt, count = findChar(';', line, count)
            args.append([0, nxt])
        elif line[count] in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
            if len(line) < 1:
                break
            nxt, count = findChar(';', line, count)
            args.append([1, nxt])
        else:
            if len(line) < 1:
                break
            nxt, count = findChar(';', line, count)
            args.append([2, nxt])
        count += 2
            
    return tokenClass(command, args, line_num)

def argsCheck(args_num : int, tokens : tokenClass):
    if len(tokens.args) < args_num:
        print("Error in line", tokens.line, "; Not enough Args")
        return False
    if len(tokens.args) < args_num:
        print("Error in line", tokens.line, "; Too many Args")
        return False
    return True

def  checkType(arg_num, tokens : tokenClass, target : int):
    if tokens.args[arg_num][0] != target:
        return False
    return True

def checkForVal(string):
    return True if string[0] == "#" else False

def executeLine(tokens : tokenClass, line_num):
    global registers

    global pc
    global comp

    global do_next
    global do_exit

    global filename
    
    match tokens.command:

        case "LDM":   #This match case is for commands; add  new commands here
            if argsCheck(1, tokens):
                if  checkType(0, tokens, 0):
                    registers["acc"] = int(tokens.args[0][1].lstrip("#"))
        
        case "LDD":
            if argsCheck(1, tokens):
                if  checkType(0, tokens, 1):
                    temp = lc.getline(filename, int(tokens.args[0][1]))
                    if checkForVal(temp):
                        registers["acc"] = int(temp.lstrip("#"))
        
        case "LDI":
            if argsCheck(1, tokens):
                if  checkType(0, tokens, 1):
                    temp = tokeniseLine(lc.getline(filename, int(tokens.args[0][1])), line_num).args[0][1]
                    if not(checkForVal(temp)):
                        temp = lc.getline(filename, int(temp))
                        if checkForVal(temp):
                            registers["acc"] = int(temp.lstrip("#"))

        case "LDX":
            if argsCheck(1, tokens):
                if  checkType(0, tokens, 1):
                    temp = lc.getline(filename, int(tokens.args[0][1]) + int(registers["ix"]))
                    if checkForVal(temp):
                        registers["acc"] = int(temp.lstrip("#"))
        
        case "LDR":
            if argsCheck(1, tokens):
                if checkType(0, tokens, 0):
                    registers["ix"] = tokens.args[0][1].lstrip("#")

        case "MOV":
            if argsCheck(1, tokens):
                if checkType(0, tokens, 2):
                    registers[tokens.args[0][1].lower()] = registers["acc"]
        case "STO":
            if argsCheck(1, tokens):
                if checkType(0, tokens, 1):
                    replace_line(filename, int(tokens.args[0][1]), "#" + str(registers["acc"]))
        
        case "ADD":
            if argsCheck(1, tokens):
                if checkForVal(tokens.args[0][1]):
                    registers["acc"] += int(tokens.args[0][1].lstrip("#"))
                elif tokens.args[0][1][0] in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                    temp = lc.getline(filename, int(tokens.args[0][1]))
                    if checkForVal(temp):
                        registers["acc"] += int(temp.lstrip("#"))

        case "SUB":
            if argsCheck(1, tokens):
                if checkForVal(tokens.args[0][1]):
                    registers["acc"] -= int(tokens.args[0][1].lstrip("#"))
                elif tokens.args[0][1][0] in ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]:
                    temp = lc.getline(filename, int(tokens.args[0][1]))
                    if checkForVal(temp):
                        registers["acc"] -= int(temp.lstrip("#"))

        case "INC":
            if argsCheck(1, tokens):
                if checkType(0, tokens, 2):
                    registers[tokens.args[0][1].lower()] += 1

        case "DEC":
            if argsCheck(1, tokens):
                if checkType(0, tokens, 2):
                    registers[tokens.args[0][1].lower()] -= 1

        case "JMP":
            if argsCheck(1, tokens):
                if  checkType(0, tokens, 1):
                    pc = int(tokens.args[0][1])
                    do_next = False

        case "CMP":
            if argsCheck(1, tokens):
                if checkType(0, tokens, 0):
                    if registers["acc"] == int(tokens.args[0][1][1:]):
                        comp = True
                    else:
                        comp = False
                elif checkType(0, tokens, 1):
                    temp = lc.getline(filename, int(tokens.args[0][1]) - 1)
                    if checkForVal(temp):
                        if registers["acc"] == int(temp.lstrip("#")):
                            comp = True
                        else:
                            comp = False
        
        case "CMI":
            if argsCheck(1, tokens):
                if  checkType(0, tokens, 1):
                    temp = lc.getline(filename, int(tokens.args[0][1]))
                    if not(checkForVal(temp)):
                        temp = lc.getline(filename, int(temp))
                        if checkForVal(temp):
                            if registers["acc"] == int(temp.lstrip("#")):
                                comp = True
                            else:
                                comp = False
        
        case "JPE":
            if comp:
                if argsCheck(1, tokens):
                    if checkType(0, tokens, 1):
                        pc = int(tokens.args[0][1])
                        do_next = False
        
        case "JPN":
            if not(comp):
                if argsCheck(1, tokens):
                    if checkType(0, tokens, 1):
                        pc = int(tokens.args[0][1])
                        do_next = False

        case "IN":
            if argsCheck(0, tokens):    
                registers["acc"] = int(input("Input :\n"))

        case "OUT":
            if argsCheck(0, tokens):
                print("Output :\n" + str(registers["acc"]))

        case "END":
            do_exit = True

while not(do_exit):
    pc += 1 if do_next else 0
    do_next = True
    if debug:
        print("EXECUTING : ", pc)
    line = tokeniseLine(lc.getline(filename, pc), pc)
    executeLine(line, pc)
    lc.clearcache()
    if debug:
        print("ACC : ", registers["acc"], "\nIX : ", registers["ix"])

print("Process Exited")