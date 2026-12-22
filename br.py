import random, time, copy
import math as maths #I refuse to use american spelling
runfile = "C:\\Users\\phoen\\Downloads\\CODE PROJECTS\\Brainyay\\codeby.txt"
def sect_print():
    print()
    print()
    print("---------------------")
    print()
    print()

def stack_out(stack: list): #print
    if len(stack)!= 0:
        return str(stack[-1])
    else:
        return "0"
    
def to_cell(thing: str):
    try:
        #thing is an int
        return int(thing)
    except:
        try:
            #thing is a float
            return maths.floor(float(thing))
        except:
            try:
                #thing is a char
                return ord(str(thing))
            except:
                #thing is a string or Null
                return 0
        
        

        

def interpret(code: str):
    code = list(code)

    c_stack = []
    jump = [None] *len(code)
    functions = {}
    function_callbacks = []
    pointer_callbacks = []


    tape = [0] *30000
    stack = []
    pointer = 0
    cp = 0

    for index, comm in enumerate(code):
        if comm == "(":
            c_stack.append(index)
        elif comm == ")":
            jump[index] = c_stack.pop()
            jump[jump[index]] = index

    sect_print()

    while cp < len(code):
        command = code[cp]
        match command:
            case ">":
                pointer += 1
            case "<":
                pointer -= 1
            case "+":
                tape[pointer] += 1
            case "-":
                tape[pointer] -= 1
            case ".":
                print(chr(tape[pointer]), end="")
            case ",":
                tape[pointer] = ord(input(": "))
            case ";":
                tape[pointer] = int(input(": "))
            case ":":
                print(tape[pointer], end="")

            case "(":
                if tape[pointer] == 0:
                    cp = jump[cp]
            case ")":
                if tape[pointer] != 0 and code[cp-1]!="'":
                    cp = jump[cp]


            case "[":
                m = []
                cp+=1
                depth_temp = 1
                while depth_temp > 0:
                    if code[cp] == "[":
                        depth_temp += 1 #fix this by adding an escape character
                    elif code[cp] == "]":
                        depth_temp -= 1
                    if depth_temp != 0:
                        m.append(code[cp])
                        cp+=1
                m = "".join(m)
                stack.append(m)

            case "]":
                pass


            case "#":
                print(stack_out(stack), end="")

            case "^":
                stack.append(str(tape[pointer]))
            case "i":
                stack.append(input(": "))
            case "v":
                tape[pointer] = to_cell(stack[-1])
            case "c":
                stack = []

            case "a":
                stack[-1] = ord(stack[-1]) #letter to number
            case "o":
                stack[-1] = chr(int(stack[-1])) #number to letter

            case "!": #with a $ or T it can take in an index to pop
                try:
                    stack.pop()
                except:
                    pass
            case "*":
                try:
                    tape[pointer] = to_cell(stack.pop())
                except:
                    tape[pointer] = 0
                        
                
            case "D":
                stack.remove(stack[-1]) #deletes the first occurance of an element

            case "A":
                stack.append(stack[int(stack[-1])])
            case "&":
                stack.append(stack.index(stack[-1]))

            case "I":
                stack.insert(int(stack[-1]), str(stack[-2]))
            case "R":
                stack.reverse()
            case "S":
                stack.append(stack.pop(-2)) #pops the second to last element from the stack and pushes it. Basically switching the last 2
            case "d":
                stack.append(stack[-1])

            case "s":
                stack.append(stack[-2][int(stack[-1])])  #[cat, dog, 2]  will append g because it is the element at index 2 in dog [cat, dog, 2, g]

             
            
            case "l":
                stack.append(len(stack[-1]))
            case "L":
                stack.append(len(stack))
            case "C":
                stack.append(stack.count(stack[-1]))

            case "$":
                match code[cp+1]:
                    case "+":
                        stack.append(str( float(stack[-1]) + float(stack[-2]) ))
                    case "-":
                        stack.append(str( float(stack[-2]) - float(stack[-1]) ))  #[10][2]$- = 8   [10,2] [10,2,8]
                    case "/":
                        stack.append(str( float(stack[-2]) / float(stack[-1]) ))
                    case "%":
                        stack.append(str( float(stack[-2]) % float(stack[-1]) ))
                    case "*":
                        stack.append(str( float(stack[-2]) * float(stack[-1]) ))
                    case ">":
                        stack.append(str(int(float(stack[-2]) > float(stack[-1]))))
                    case "<":
                        stack.append(str(int(float(stack[-2]) < float(stack[-1]))))
                    case "=":
                        stack.append(str(int(stack[-2] == stack[-1])))
                    case "_":
                        stack.append(str(str(stack[-2]) + str(stack[-1])))

                    case "p":   #pop element at index
                        tape[pointer] = stack.pop(int(stack[-1]))
                    case "!":
                        stack.pop(int(stack[-1]))
                    case "`":
                        if stack[-1] == "0":
                            stack[-1] = "1"
                        else:
                            stack[-1] = "0"
                    case "t":
                        time.sleep(int(stack[-1]))
                    case "r":
                        stack[-1] = str(int(round(float(stack[-1]))))

                    case _:
                        pass
                cp+=1

            case "T":
                match code[cp+1]:
                    case "*":
                        tape[pointer] = stack.pop(int(tape[pointer]))
                    case "!":
                        stack.pop(int(tape[pointer]))
                    case "I":
                        stack.insert(int(tape[pointer]), str(stack[-1]))
                    case "D":
                        stack.remove(str(tape[pointer]))
                    case "A":
                        stack.append(stack[tape[pointer]])
                    case "s":
                        stack.append(stack[-1][tape[pointer]])
                    case "C":
                        stack.append(stack.count(str(tape[pointer])))
                    case "~":
                        tape[pointer] = random.randint(0,tape[pointer])
                    case "j":
                        pointer = tape[pointer]
                    case "m":
                        pointer += int(tape[pointer])
                    case "&":
                        stack.append(stack.index(tape[pointer]))
                cp+=1

            case "~":
                tape[pointer] = random.randint(0,stack[-1])
            case "t":
                time.sleep(tape[pointer])

            case "`":
                if stack[-1] == "0" or stack[-1] == "" or stack[-1] == "0.0":
                    stack[-1] = "1"
                else:
                    stack[-1] = "0"

            case "j":
                pointer = int(stack[-1])
            case "m":
                pointer += int(stack[-1])
            case "g":
                stack.append(pointer)
            case "p":
                pointer_callbacks.append(pointer)
            case "P":
                pointer = pointer_callbacks.pop()
            case "r":
                pointer = 0

            case "{":
                if cp not in functions.values():
                    functions[stack[-1]] = cp
                    while code[cp] != "}":
                        cp += 1
            case "}":
                if len(function_callbacks)>0:
                    cp = function_callbacks.pop()
            case "@":
                function_callbacks.append(cp)
                cp = functions[stack[-1]]
            
            
            case "N":
                print(stack, end="")
            case "n":
                print("\n")

        cp+=1
        while not 0 <= pointer <= 30000:
            if pointer > 30000:
                pointer = pointer - 30001 #1 over = 0
            elif pointer < 0:
                pointer = pointer + 30001 #1 under = 30000

    sect_print()

if input("t/f: ") == "t":
    interpret(str(input("| ")))
else:
    with open(runfile, "r") as file:
        interpret(file.read())

while True:
    if input("press enter to close this window or input r to reset: ") == "r":
        if input("t/f: ") == "t":
            interpret(str(input("| ")))
        else:
            with open(runfile,"r") as file:
                interpret(file.read())
    else:
        quit()
        exit()
