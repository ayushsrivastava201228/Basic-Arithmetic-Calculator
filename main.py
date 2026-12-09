#This basic calculator can calculate outputs up to 8 characters and displays decimals up to the thousandths.
#--------------------------------------------------------------------------

#Canvas Size
#--------------------------------------------------------------------------
set_size(400,600)

#Variables
#--------------------------------------------------------------------------
y1 = 175
y2 = 275
y3 = 375
y4 = 475
xb = 0
x = 0
y = 0
ty1 = 235
ty2 = 335
ty3 = 435
ty4 = 535

#Visual Functions
#--------------------------------------------------------------------------

#This function makes text for all the buttons    
def text_nums_ops():
    #Numbers
    for i in range(3):
        text = Text(str(1+(i*1)))
        text.set_font("45pt Arial")
        text.set_color(Color.white)
        text.set_position(33 + (i*100), ty1)
        add(text)
    for i in range(3):
        text = Text(str(3+(i+1)))
        text.set_font("45pt Arial")
        text.set_color(Color.white)
        text.set_position(33 + (i*100), ty2)
        add(text)
    for i in range(3):
        text = Text(str(6+(i+1)))
        text.set_font("45pt Arial")
        text.set_color(Color.white)
        text.set_position(33 + (i*100), ty3)
        add(text)
        
    text = Text("0")
    text.set_font("45pt Arial")
    text.set_color(Color.white)
    text.set_position(33, ty4)
    add(text)
    
    #Operators/Others
    text = Text("C")
    text.set_color(Color.red)
    text.set_font("40pt Arial")
    text.set_position(131, ty4)
    add(text)
    
    text = Text("+")
    text.set_color(Color.blue)
    text.set_font("50pt Arial")
    text.set_position(230, ty4+3)
    add(text)
    
    text = Text("-")
    text.set_color(Color.blue)
    text.set_font("70pt Arial")
    text.set_position(335, ty3+5)
    add(text)
    
    text = Text("*")
    text.set_color(Color.blue)
    text.set_font("75pt Arial")
    text.set_position(331, ty2+36)
    add(text)
    
    text = Text("/")
    text.set_color(Color.blue)
    text.set_font("45pt Arial")
    text.set_position(341, ty1)
    add(text)
    
    text = Text("=")
    text.set_color(Color.white)
    text.set_font("50pt Arial")
    text.set_position(331, ty4+3)  
    add(text)
        
#This function creates all of the black squares (buttons) for the calculator
def button_pos():
    ab = 0
    for i in range(16):
        if ab <=3:
            xb = 20 + (ab*100)
            rect = Rectangle(60, 80)
            rect.set_position(xb,y1)
            add(rect)
            ab += 1
        
        elif i>3 and i<=7:
            if ab > 3 and ab <= 7:
                xb = 20 + ((ab-4)*100)
                rect = Rectangle(60, 80)
                rect.set_position(xb, y2)
                add(rect)
                ab += 1
                
        elif i>7 and i<= 11:
            if ab > 7 and ab <= 11:
                xb = 20 + ((ab-8)*100)
                rect = Rectangle(60, 80)
                rect.set_position(xb, y3)
                add(rect)
                ab += 1
        elif i>11 and i<=15:
            if ab>7 and ab<=15:
                xb = 20 + ((ab-12)*100)
                rect = Rectangle(60, 80)
                if ab==15:
                    rect.set_color(Color.orange)
                rect.set_position(xb, y4)
                add(rect)
                ab += 1
                
#Base
#--------------------------------------------------------------------------
base = Rectangle(400,600)
base.set_color(Color.grey)
add(base)

#Basic Output
#--------------------------------------------------------------------------
base = Rectangle(350,100)
base.set_position(25,25)
add(base)
output = Text("0")
output.set_position(50, 97.5)
output.set_font("50pt Arial")
output.set_color(Color.white)
add(output)

#Buttons
button_pos()
text_nums_ops()

#Output: Internal Functions/Operations/Variables
#--------------------------------------------------------------------------
#These variables remember what the calculator is doing
screen = "0"
first = 0
op = ""
start_new = True

#The buttons in rows and colums in a list
labels = [["1", "2", "3", "/"],
          ["4", "5", "6", "*"],
          ["7", "8", "9", "-"],
          ["0", "C", "+", "="]]

#This function does the math using first, op, and the number on the screen
def do_math():
    global screen
    second = float(screen)
    
    if op == "+":
        answer = first+second
    elif op == "-":
        answer = first - second
    elif op == "*":
        answer = first * second
    elif op == "/":
        if second == 0:
            screen = "Error"
            return
        answer = first / second
        
    answer = round(answer, 3)
    if answer == int(answer):
        answer = int(answer)

    if answer > 99999999 or answer < -99999999:
        screen = "Error"
        return
    
    screen = str(answer)

#This function runs every time you click
def click(*args):
    global screen, first, op, start_new
    
    #Get the x and y of the click
    if len(args) == 1:
        x = args[0].get_x()
        y = args[0].get_y()
    else:
        x = args[0]
        y = args[1]
    
    #Which colums was clicked
    if x >= 20 and x <= 80:
        col = 0
    elif x >= 120 and x <= 180:
        col = 1
    elif x >= 220 and x <= 280:
        col = 2
    elif x >= 320 and x <= 380:
        col = 3
    else:
        return
    
    #Which row was clicked
    if y >= y1 and y <= y1 + 80:
        row = 0
    elif y >= y2 and y <= y2 + 80:
        row = 1
    elif y >= y3 and y <= y3 + 80:
        row = 2
    elif y >= y4 and y <= y4 + 80:
        row = 3
    else: 
        return
    
    button = labels[row][col]
    
    if button == "C":
        screen = "0"
        first = 0
        op = ""
        start_new = True
        
    elif button == "+" or button == "-" or button == "*" or button == "/":
        if screen == "Error":
            return
        if op != "" and start_new == False:
            do_math()
            if screen == "Error":
                op = ""
                start_new = True
                output.set_text(screen)
                return
        first = float(screen)
        op = button
        start_new = True
        
    elif button == "=":
        if screen == "Error" or op == "":
            return
        do_math()
        op = ""
        start_new = True
    else:
        if start_new == True or screen == "0" or screen == "Error":
            screen = button
            start_new = False
        elif len(screen) < 8:
            screen = screen + button
    output.set_text(screen)

add_mouse_click_handler(click)
Displaying Calculator.txt.
