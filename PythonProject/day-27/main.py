from tkinter import *
def button_clicked():
    kilometer = float(entry.get()) * 1.60934
    kilometer = round(kilometer)
    converted["text"] = kilometer


window = Tk()
window.title("Miles to KM converter")
window.config(padx=10, pady=20)

# Entry
entry = Entry(width=10)
entry.grid(column=1, row=0)

# Label
miles = Label(text="Miles")
equal = Label(text="is equal to")
converted = Label(text = "0")
km = Label(text="Km")

miles.grid(column=2, row=0)
equal.grid(column=0, row=1)
converted.grid(column=1, row=1)
km.grid(column=2, row=1)

# Button
calculate_button = Button(text="Calculate", command=button_clicked)
calculate_button.grid(column=1, row=2)
window.mainloop()