from tkinter import *

def button_press(num):
    global equationtext
    equationtext = equationtext + str(num)
    equationlabel.set(equationtext)

def equals():
    global equationtext

    try:
        total = str(eval(equationtext))

        equationlabel.set(total)

        equationtext = total

    except SyntaxError:
        equationlabel.set("Syntax Error!!")
        equationtext = ''

    except ZeroDivisionError:
        equationlabel.set("Arithmetic Error!!")
        equationtext = ''



def percent():
    global equationtext

    try:
        equationtext = str(float(equationtext) / 100)
        equationlabel.set(equationtext)
    except:
        equationlabel.set("Error")
        equationtext = ""

def reversesignn():
    global equationtext

    try:
        value = -float(equationtext)

        if value.is_integer():
            equationtext = str(int(value))
        else:
            equationtext = str(value)

        equationlabel.set(equationtext)

    except:
        equationlabel.set("Error")
        equationtext = ""


def clear():
    global equationtext

    equationlabel.set('')
    equationtext = ''

win = Tk()

win.geometry('400x600')
win.resizable(False, False)
icon = PhotoImage(file='C:\\Users\\swraj\\OneDrive\\Desktop\\calculator_pic.png')
win.iconphoto(True, icon)
win.config(bg = 'black')
win.title('Calculator')

equationtext = ''

equationlabel = StringVar()


label = Label(win, textvariable=equationlabel, font = ('Arial, 35'), bg = 'black', fg = 'white',padx=20, pady = 40, anchor='e')
label.pack(fill = X)

frame = Frame(win)
frame.pack(fill=BOTH, expand=TRUE, padx = 15, pady = 15)
frame.columnconfigure(0, weight=1)
frame.columnconfigure(1, weight=1)
frame.columnconfigure(2, weight=1)
frame.columnconfigure(3, weight=1)

frame.rowconfigure(0, weight=1)
frame.rowconfigure(1, weight=1)
frame.rowconfigure(2, weight=1)
frame.rowconfigure(3, weight=1)
frame.rowconfigure(4, weight=1)


frame.config(bg = 'black')


clearbutton = Button(frame, text = "CE", font = ('Arial', 20, 'bold'), command = clear, bg = "#3FC1C3", relief=FLAT)
clearbutton.grid(row = 0, column = 0, sticky=NSEW, padx=5, pady=5)

sign = Button(frame, text = "+/-", font = ('Arial', 20, 'bold'), command = reversesignn, relief=FLAT, bg = "#3FC1C3")
sign.grid(row = 0, column = 1, sticky=NSEW, padx=5, pady=5)

percentage = Button(frame, text = "%", font = ('Arial', 20, 'bold'), command = percent, relief=FLAT, bg = "#3FC1C3")
percentage.grid(row = 0, column = 2, sticky=NSEW, padx=5, pady=5)

divide = Button(frame, text = "/", font = ('Arial', 20, 'bold'), command = lambda: button_press('/'), relief=FLAT, bg = "#3FC1C3")
divide.grid(row = 0, column = 3, sticky=NSEW, padx=5, pady=5)

multiply = Button(frame, text = "*", font = ('Arial', 20, 'bold'), command = lambda: button_press('*'), relief=FLAT, bg = "#3FC1C3")
multiply.grid(row = 1, column = 3, sticky=NSEW, padx=5, pady=5)

minus = Button(frame, text = "-", font = ('Arial', 20, 'bold'), command = lambda: button_press('-'), relief=FLAT, bg = "#3FC1C3")
minus.grid(row = 2, column = 3, sticky=NSEW, padx=5, pady=5)

add = Button(frame, text = "+", font = ('Arial', 20, 'bold'), command = lambda: button_press('+'), relief=FLAT, bg = "#3FC1C3")
add.grid(row = 3, column = 3, sticky=NSEW, padx=5, pady=5)

decimal = Button(frame, text = ".", font = ('Arial', 20, 'bold'), command = lambda: button_press('.'), relief=FLAT, bg = "#1C1C1C", fg = "white")
decimal.grid(row = 4, column = 2, sticky=NSEW, padx=5, pady=5)

equal = Button(frame, text = "=", font = ('Arial', 20, 'bold'), command = equals, relief=FLAT, bg = "#3FC1C3")
equal.grid(row = 4, column = 3, sticky=NSEW, padx=5, pady=5)


button7 = Button(frame, text = 7, font = ('Arial', 20, 'bold'), command = lambda: button_press(7), relief=FLAT, bg = "#1C1C1C", fg = "white")
button7.grid(row = 1, column = 0, sticky=NSEW, padx=5, pady=5)

button8 = Button(frame, text = 8, font = ('Arial', 20, 'bold'), command = lambda: button_press(8), relief=FLAT, bg = "#1C1C1C", fg = "white")
button8.grid(row = 1, column = 1, sticky=NSEW, padx=5, pady=5)

button9 = Button(frame, text = 9, font = ('Arial', 20, 'bold'), command = lambda: button_press(9), relief=FLAT, bg = "#1C1C1C", fg = "white")
button9.grid(row = 1, column = 2, sticky=NSEW, padx=5, pady=5)

button4 = Button(frame, text = 4, font = ('Arial', 20, 'bold'), command = lambda: button_press(4), relief=FLAT, bg = "#1C1C1C", fg = "white")
button4.grid(row = 2, column = 0, sticky=NSEW, padx=5, pady=5)

button5 = Button(frame, text = 5, font = ('Arial', 20, 'bold'), command = lambda: button_press(5), relief=FLAT, bg = "#1C1C1C", fg = "white")
button5.grid(row = 2, column = 1, sticky=NSEW, padx=5, pady=5)

button6 = Button(frame, text = 6, font = ('Arial', 20, 'bold'), command = lambda: button_press(6), relief=FLAT, bg = "#1C1C1C", fg = "white")
button6.grid(row = 2, column = 2, sticky=NSEW, padx=5, pady=5)

button1 = Button(frame, text = 1, font = ('Arial', 20, 'bold'), command = lambda: button_press(1), relief=FLAT, bg = "#1C1C1C", fg = "white")
button1.grid(row = 3, column = 0, sticky=NSEW, padx=5, pady=5)

button2 = Button(frame, text = 2, font = ('Arial', 20, 'bold'), command = lambda: button_press(2), relief=FLAT, bg = "#1C1C1C", fg = "white")
button2.grid(row = 3, column = 1, sticky=NSEW, padx=5, pady=5)

button3 = Button(frame, text = 3, font = ('Arial', 20, 'bold'), command = lambda: button_press(3), relief=FLAT, bg = "#1C1C1C", fg = "white")
button3.grid(row = 3, column = 2, sticky=NSEW, padx=5, pady=5)

button0 = Button(frame, text = 0, font = ('Arial', 20, 'bold'), command = lambda: button_press(0), relief=FLAT, bg = "#1C1C1C", fg = "white")
button0.grid(row = 4, column = 0, columnspan=2, sticky=NSEW, padx=5, pady=5)


win.mainloop()