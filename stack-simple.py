#Global variables
stack = [0] * 5
basePtr = 0
topPtr = -1
stackfull = 5

def push(item):
    global topPtr, basePtr, stack

    if topPtr < stackfull-1:
        topPtr += 1
        stack[topPtr] = item
        print("Value is Pushed..")
    else:
        print("stack is full, cannot push..")

def pop():
    global topPtr, basePtr
    if topPtr == basePtr -1:
        print("Stack is empty, cannot pop..")
    else:
        item = stack[topPtr]
        stack[topPtr] = 0
        topPtr -= 1
        print(f"value {item} is popped..")

def printStack():
    for i in range(5):
        print(stack[i])

def main():
    print("STACK PROGRAM")
    print("1.Push(), 2.Pop() 3.Print() 4.Quit")
    choice = int(input("Enter you choice:"))
    while choice != 4:
        if choice == 1:
            item = int(input("Enter a value:"))
            push(item)
        elif choice == 2:
            pop()
        elif choice == 3:
            printStack()
        else:
            print("invalid")

        print("1.Push(), 2.Pop() 3.Print() 4.Quit")
        choice = int(input("Enter you choice:"))


if __name__=="__main__":
    main()