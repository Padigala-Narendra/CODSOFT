from tkinter import *
root = Tk()
root.title("Calculator")
root.geometry("380x600")
root.config(bg="#f5f5f5")
root.resizable(False, False)
expression = ""
input_text = StringVar()
def press(num):
    global expression
    expression += str(num)
    input_text.set(expression)
def equal():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""
def clear():
    global expression
    expression = ""
    input_text.set("")
entry = Entry(
    root,
    textvariable=input_text,
    font=("Arial", 30),
    bg="white",
    fg="#222222",
    bd=0,
    justify="right"
)
entry.pack(fill="both", ipadx=8, ipady=30, padx=15, pady=20)
frame = Frame(root, bg="#f5f5f5")
frame.pack()
style = {
    "font": ("Arial", 18, "bold"),
    "width": 5,
    "height": 2,
    "bd": 0
}
# Row 1
Button(frame, text="C", bg="#ff6b6b", fg="white",
       command=clear, **style).grid(row=0, column=0, padx=8, pady=8)
Button(frame, text="/", bg="#ffd166", fg="black",
       command=lambda: press("/"), **style).grid(row=0, column=1, padx=8, pady=8)
Button(frame, text="*", bg="#ffd166", fg="black",
       command=lambda: press("*"), **style).grid(row=0, column=2, padx=8, pady=8)
Button(frame, text="-", bg="#ffd166", fg="black",
       command=lambda: press("-"), **style).grid(row=0, column=3, padx=8, pady=8)
# Row 2
Button(frame, text="7", bg="white", fg="#333333",
       command=lambda: press("7"), **style).grid(row=1, column=0, padx=8, pady=8)
Button(frame, text="8", bg="white", fg="#333333",
       command=lambda: press("8"), **style).grid(row=1, column=1, padx=8, pady=8)
Button(frame, text="9", bg="white", fg="#333333",
       command=lambda: press("9"), **style).grid(row=1, column=2, padx=8, pady=8)
Button(frame, text="+", bg="#ffd166", fg="black",
       command=lambda: press("+"), **style).grid(row=1, column=3, padx=8, pady=8)
# Row 3
Button(frame, text="4", bg="white", fg="#333333",
       command=lambda: press("4"), **style).grid(row=2, column=0, padx=8, pady=8)
Button(frame, text="5", bg="white", fg="#333333",
       command=lambda: press("5"), **style).grid(row=2, column=1, padx=8, pady=8)
Button(frame, text="6", bg="white", fg="#333333",
       command=lambda: press("6"), **style).grid(row=2, column=2, padx=8, pady=8)
Button(frame, text="=", bg="#6c63ff", fg="white",
       command=equal, **style).grid(row=2, column=3, rowspan=2, padx=8, pady=8)
# Row 4
Button(frame, text="1", bg="white", fg="#333333",
       command=lambda: press("1"), **style).grid(row=3, column=0, padx=8, pady=8)
Button(frame, text="2", bg="white", fg="#333333",
       command=lambda: press("2"), **style).grid(row=3, column=1, padx=8, pady=8)
Button(frame, text="3", bg="white", fg="#333333",
       command=lambda: press("3"), **style).grid(row=3, column=2, padx=8, pady=8)
# Row 5
Button(frame, text="0", bg="white", fg="#333333",
       command=lambda: press("0"),
       font=("Arial", 18, "bold"),
       width=12,
       height=2,
       bd=0).grid(row=4, column=0, columnspan=2, padx=8, pady=8)
Button(frame, text=".", bg="white", fg="#333333",
       command=lambda: press("."), **style).grid(row=4, column=2, padx=8, pady=8)
root.mainloop()