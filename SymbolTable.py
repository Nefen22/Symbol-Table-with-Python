from StaticError import *
from Symbol import *
from functools import *

#check if item wwith name in table
def checkInTable(name, table):
    return True in [name == x for x in table]

#check name is correct
def checkName(name, cur = 0):
    if len(name) == 0:
        return True
    if cur == 0:
        if name[0] == "_" or name[0].isupper() or name[0].isdigit():
            return False
    return (name[0].isalnum() or name[0] == "_") and checkName([name[x] for x in range(1, len(name))], cur + 1)

#get final item
def getF(table, name, item = None, block = 0):
    if len(table) == 0:
        return item
    if table[0][0].name == name and table[0][1] >= block:
        newitem = table[0]
        return getF([table[x] for x in range(1, len(table))], name, newitem, table[0][1])
    return getF([table[x] for x in range(1, len(table))], name, item, block)

#get item with name
def getItem(table, name):
    if len(table) == 0:
        return None
    if table[0][0].name == name:
        return table[0]
    return getItem([table[x] for x in range(1, len(table))], name)

#srcList => [Symbol, block, value]
def cpyList(srcList, excpName = None, blockCheck = None, value = None):
    if value != None:
        return [[Symbol(item[0].name, item[0].typ), item[1], item[2]] if item[0].name != excpName else [Symbol(item[0].name, item[0].typ), item[1], value] for item in srcList]
    return [[Symbol(item[0].name, item[0].typ), item[1]]
            for item in srcList if item[0].name != excpName and item[1] < blockCheck]
#check string
def checkstr(str, length, cur = 0):
    if len(str) == 0:
        return True
    if (cur == 0 and str[0] != "'") or (cur == length - 1 and str[0] != "'") or not (str[0].isalnum() or str[0] == "'"):
        return False
    return checkstr([str[x] for x in range(1, len(str))], length, cur + 1)

#update list
def updatedList(table, name, typ, block, value = None):
    new_item = [Symbol(name, typ), block, value]
    return table + [new_item]

#fix value
def fixVal(table, name, typ, block, value = None):
    return updatedList(table, name, typ, block, value)

#sort list with block
def sortList(srclist):
    return sorted(srclist, key=lambda x: x[1])

#return a string to print an item
def printItem(item):
    return item[0].name + "//" + str(item[1])

#return list of variable 
def printList(srclist, checklist=[]):
    if not srclist:
        return []
    if len(srclist) == 1:
        if not srclist[0][0].name in checklist:
            return [printItem(srclist[0])]
        else:
            return []
    if srclist[-1][0].name in checklist:
        return printList([srclist[x] for x in range(0, len(srclist) - 1)], checklist)
    nextChecklist = checklist + [srclist[-1][0].name]
    return [printItem(srclist[-1])] + printList([srclist[x] for x in  range(0, len(srclist) - 1)], nextChecklist)
    
#check for space in input is right
def spaceCheck(cmd):
    listSpace = [i for i, val in enumerate(cmd) if val == " "]
    return 0 not in listSpace and len([x for x in listSpace if x + 1 in listSpace]) == 0 and len(cmd) - 1 not in listSpace

########################################################################################################################################
########################################################################################################################################

#cmd[1] = name
#cmd[2] = type
def cmdInsert(cmd, table, block):
    command = cmd.split()
    if len(command) != 3 or not checkName(command[1]) or not spaceCheck(cmd):
        raise InvalidInstruction(cmd)
    
    if command[2] != "string" and command[2] != "number":
        raise InvalidInstruction(cmd)
    
    Item = getF(table, command[1])
    if Item == None:
        updateTable = updatedList(table, command[1], command[2], block)

        return "success", updateTable, block
    if block == Item[1]:
        raise Redeclared(cmd)
    
    #cpy = cpyList(table, command[1])
    return "success", updatedList(table, command[1], command[2], block), block
    
#Item[0] = Symbol
def cmdAssign(cmd, table, block):
    command = cmd.split()
    if len(command) != 3 or not checkName(command[1]) or not spaceCheck(cmd):
        raise InvalidInstruction(cmd)
    Item = getF(table, command[1])
    if Item == None:
        raise Undeclared(cmd)    
    
    if Item[0].typ == "number":    
        getItem2 = getF(table, command[2])
        if checkName(command[2]):
            if getItem2 == None:
                raise Undeclared(cmd)
            if getItem2[0].typ != Item[0].typ:
                raise TypeMismatch(cmd)
            if len(getItem2) == 3:
                updateTab = fixVal(table, Item[0].name, Item[0].typ,  Item[1] , getItem2[2])
                return "success", updateTab, block 
            updateTab1 = fixVal(table, Item[0].name, Item[0].typ,  Item[1])
            return "success", updateTab1, block 
        if command[2].isdigit() and getItem2 == None:
            updateTab6 = fixVal(table, Item[0].name, Item[0].typ,  Item[1], command[2])
            return "success", updateTab6, block
        if checkstr(command[2], len(command[2])):
            raise TypeMismatch(cmd)
        raise InvalidInstruction(cmd)
    
    if Item[0].typ == "string":   
        getItem3 = getF(table, command[2])       
        if checkName(command[2]):
            if getItem3 == None:
                raise Undeclared(cmd)
            if getItem3[0].typ != Item[0].typ:
                raise TypeMismatch(cmd)
            if len(getItem3) == 3:
                updateTab3 = fixVal(table, Item[0].name, Item[0].typ,  Item[1] , getItem3[2])
                return "success", updateTab3, block
            updateTab4 = fixVal(table, Item[0].name, Item[0].typ,  Item[1])
            return "success", updateTab4, block
        if command[2].isdigit():
            raise TypeMismatch(cmd)
        if not checkstr(command[2], len(command[2])):
            raise InvalidInstruction(cmd)
        updateTab5 = fixVal(table, Item[0].name, Item[0].typ,  Item[1] , command[2])
        return "success", updateTab5, block 
    raise TypeMismatch(cmd)
    

def cmdBegin(cmd, table, block):
    command = cmd.split()
    if len(command) != 1 or not spaceCheck(cmd):
        raise InvalidInstruction(cmd)
    #print(table)
    return None, table, block + 1

def cmdEnd(cmd, table, block):
    command = cmd.split()
    if len(command) != 1 or not spaceCheck(cmd):
        raise InvalidInstruction(cmd)
    if block < 1:
        raise UnknownBlock()
    updateTab = cpyList(table, None, block)
    return None, updateTab, block - 1

def cmdLookup(cmd, table, block):
    command = cmd.split()
    if len(command) != 2 or not checkName(command[1]) or not spaceCheck(cmd):
        raise InvalidInstruction(cmd)
    reItem = getF(table, command[1])
    if reItem == None:
        raise Undeclared(cmd)
    return ["success", reItem[1]], table, block

def subPrint(str, reverse = False):
    if len(str) == 0 or str[0] == "":
        return ""
    if len(str) == 1:
        return str[0]
    if not reverse:
        return subPrint([str[x] for x in range(1, len(str))], reverse) + " " + str[0]
    return str[0] + " " + subPrint([str[x] for x in range(1, len(str))], reverse)

def cmdPrint(cmd, table, block):
    command = cmd.split()
    if len(command) != 1 or not spaceCheck(cmd):
        raise InvalidInstruction(cmd)
    sortedL = sortList(table)
    return ["success", subPrint(printList(sortedL))], table, block

def cmdRePrint(cmd, table, block):
    command = cmd.split()
    if len(command) != 1 or not spaceCheck(cmd):
        raise InvalidInstruction(cmd)
    sortedL = sortList(table)
    return ["success", subPrint(printList(sortedL), True)], table, block

def checkSymbol(str, table, block):
    if str =="" or str[0] == " ":
        raise InvalidInstruction("Invalid command")
    cmd = str.split()
    if len(cmd) == 0:
        return None, table, block
    #print(cmd)
    if cmd[0] == "ASSIGN":         
            return cmdAssign(str, table, block)
    elif cmd[0] == "INSERT":
            return cmdInsert(str, table, block)
    elif cmd[0] == "BEGIN":
            return cmdBegin(str, table, block)
    elif cmd[0] == "END":
            return cmdEnd(str, table, block)
    elif cmd[0] == "LOOKUP":
            return cmdLookup(str, table, block)
    elif cmd[0] == "PRINT":
            return cmdPrint(str, table, block)
    elif cmd[0] == "RPRINT":
            return cmdRePrint(str, table, block)
    raise InvalidInstruction("Invalid command")

def STable(commands, table=[], block = 0):
    if len(commands) == 0:
        if block > 0:
            raise UnclosedBlock(block)
        return None
    reStr, newTable, newBlock = checkSymbol(commands[0], table, block)
    if isinstance(reStr, list):
        nextStr = STable([commands[x] for x in range(1,len(commands))], newTable, newBlock)
        if not isinstance(nextStr, list):
            return [str(reStr[1])] + [nextStr]
        return [str(reStr[1])] + nextStr
    #if reStr == None:
     #   return STable([commands[x] for x in range(1,len(commands))], newTable, newBlock)
    #print(reStr)
    nextStr1 = STable([commands[x] for x in range(1,len(commands))], newTable, newBlock)
    if not isinstance(nextStr1, list):
        return [reStr] + [nextStr1]
    return [reStr] + nextStr1 

def simulate(list_of_commands):
    """
    Executes a list of commands and processes them sequentially.

    Args:
        list_of_commands (list[str]): A list of commands to be executed.

    Returns:
        list[str]: A list of return messages corresponding to each command.
    """ 
    if len(list_of_commands) == 0:
        return [None]
    return [x for x in STable(list_of_commands) if x != None and x != "None"]
