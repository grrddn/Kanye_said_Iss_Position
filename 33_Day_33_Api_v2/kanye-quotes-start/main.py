from tkinter import *
import requests
import json

URL = "https://api.kanye.rest"

response = requests.get(URL)

response.raise_for_status()

data = response.json()

print(data["quote"])



def get_quote():
    global quote_text
    quote_text = canvas.itemconfig(quote_text, text="")
    response = requests.get(URL)
    response.raise_for_status()
    data = response.json()
    quote_text = canvas.create_text(150, 207, text=data["quote"], width=250, font=("Arial", 30, "bold"), fill="white")


window = Tk()
window.title("Kanye Says...")
window.config(padx=50, pady=50)

canvas = Canvas(width=300, height=414)
background_img = PhotoImage(file=r"C:\Users\danielortega\OneDrive - HOTELERA YALKUITO SA DE CV\Desktop\No Borrar Daniel\32 Web Development\02 Python\33_Day_33_Api_v2\kanye-quotes-start\background.png")
canvas.create_image(150, 207, image=background_img)
quote_text = canvas.create_text(150, 207, text=data["quote"], width=250, font=("Arial", 30, "bold"), fill="white")
canvas.grid(row=0, column=0)

kanye_img = PhotoImage(file=r"C:\Users\danielortega\OneDrive - HOTELERA YALKUITO SA DE CV\Desktop\No Borrar Daniel\32 Web Development\02 Python\33_Day_33_Api_v2\kanye-quotes-start\kanye.png")
kanye_button = Button(image=kanye_img, highlightthickness=0, command=get_quote)
kanye_button.grid(row=1, column=0)



window.mainloop()