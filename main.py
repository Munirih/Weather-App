import ttkbootstrap as ttk
from ttkbootstrap.constants import *
import requests
from tkinter import messagebox
from PIL import Image, ImageTk
import urllib.request
from dotenv import load_dotenv

load_dotenv()

import requests
import os

api_key = os.environ.get("WEATHER_API_KEY")
URL="https://api.openweathermap.org/data/2.5/weather"


def get_weather_data():
    city = city_name.get()
    if not city:
        return messagebox.showinfo("Message", "Enter a City Name")

    try:
        params = {
            "q": city,
            "appid": api_key,
            "units": "metric",
        }

        response = requests.get(URL, params=params)
        if response.status_code == 404:
            return messagebox.showerror("Error", "City Not Found")
        elif response.status_code == 200:
            weather_data = response.json()
            name = weather_data["name"]
            country = weather_data["sys"]["country"]
            desc = weather_data["weather"][0]["description"]
            icon_id = weather_data["weather"][0]["icon"]
            temp = weather_data["main"]["temp"]

            icon_url = f"https://openweathermap.org/img/wn/{icon_id}@2x.png"
            image = Image.open(requests.get(icon_url, stream=True).raw)
            icon = ImageTk.PhotoImage(image)
            icon_label.configure(image=icon)
            icon_label.image = icon

            location_label.configure(text=f"{name}, {country}")
            temperature_label.configure(text=f"🌡 {temp:.1f}°C")
            description_label.configure(text=f"{desc}")

    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error", str(e))


window = ttk.Window(themename="morph")

window.title("Weather App")
window.geometry("500x500")
window.config(padx=20, pady=20)
window.grid_columnconfigure(1, weight=1, uniform="spacer")

city_name = ttk.Entry(width=20)
city_name.grid(row=1, column=1, pady=10)

search_button = ttk.Button(text="Search", command=get_weather_data, width=10)
search_button.grid(row=2, column=1, pady=10)

location_label = ttk.Label(text="City", font=("Helvetica", 15))
location_label.grid(row=3, column=1, pady=20)

icon_label = ttk.Label(text="Icon", font=("Helvetica", 15))
icon_label.grid(row=4, column=1, pady=10)

temperature_label = ttk.Label(text="Temperature", font=("Helvetica", 15))
temperature_label.grid(row=5, column=1, pady=10)

description_label = ttk.Label(text="Description", font=("Helvetica", 15))
description_label.grid(row=6, column=1)


window.mainloop()