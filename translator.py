
from tkinter import *
from deep_translator import GoogleTranslator

def translate():
    text = input_box.get()

    result = GoogleTranslator(source='auto', target='hi').translate(text)

    output.config(text=result)

window = Tk()

window.title("Translator")

window.geometry("300x200")

input_box = Entry(window, width=30)
input_box.pack()

Button(window, text="Translate", command=translate).pack()

output = Label(window, text="")
output.pack()

window.mainloop()