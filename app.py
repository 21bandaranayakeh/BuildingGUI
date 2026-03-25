import tkinter
import math
import tkinter.messagebox
import random

root = tkinter.Tk()
root.minsize(550, 360)
root.title('Guess the number')

number = random.randint(1, 20)

def check_num():
    guess = int(text_Guess.get())

    if guess > number:
        tkinter.messagebox.showinfo('High', 'Your guess is too high.')
    elif guess < number:
        tkinter.messagebox.showinfo('Low', 'Your guess is too low.')
    elif guess == number:
        tkinter.messagebox.showinfo('Congrats', 'Your guess is correct.')
    

def btn_confirm():
    myName = text_name.get()
    tkinter.messagebox.showinfo('Hi welcome', 'Well {} I am thinking of a number between 1 and 20 please take a guess.'.format(myName))

label = tkinter.Label(root, text = 'Welcome to our game!')
label.pack()

label_name = tkinter.Label(root, text = 'What is your name?')
label_name.place(x = 10, y = 105)

text_name = tkinter.Entry(root, width = 20)
text_name.place(x = 10, y = 90)

btnOK = tkinter.Button(root, text = 'OK', command = btn_confirm)
btnOK.place(x = 200, y = 90, height = 30)

btnGuess = tkinter.Button(root, text = 'Guess', command = check_num)
btnGuess.place(x = 200, y = 150, height = 30)

text_Guess = tkinter.Entry(root, width = 20)
text_Guess.place(x = 10, y = 150)

label_Guess = tkinter.Label(root, text = 'Guess a number from 1-20')
label_Guess.place(x = 10, y = 165)

root.mainloop()

