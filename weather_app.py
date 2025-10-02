"""WeatherApp-Py
Simple Weather Forecast App (CLI + Tkinter GUI) using OpenWeatherMap API.
- Replace 'YOUR_API_KEY' with your OpenWeatherMap API key or set OPENWEATHER_API_KEY environment variable.
- No external dependencies required beyond 'requests' for API calls.
"""
import os
import requests
import tkinter as tk
from tkinter import ttk, messagebox

API_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_api_key():
    # Look for environment variable first
    key = os.environ.get('OPENWEATHER_API_KEY') or 'YOUR_API_KEY'
    return key

def kelvin_to_celsius(k):
    return k - 273.15

def fetch_weather(city, api_key=None):
    if not api_key:
        api_key = get_api_key()
    if api_key == 'YOUR_API_KEY' or not api_key:
        raise ValueError('No API key provided. Set OPENWEATHER_API_KEY environment variable or edit the script.')
    params = {'q': city, 'appid': api_key}
    resp = requests.get(API_URL, params=params, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    return data

def format_weather(data):
    name = data.get('name')
    main = data.get('main', {})
    weather = data.get('weather', [{}])[0]
    temp_c = kelvin_to_celsius(main.get('temp', 0))
    feels_c = kelvin_to_celsius(main.get('feels_like', 0))
    humidity = main.get('humidity')
    desc = weather.get('description', '').title()
    return f"""Weather for {name}:
{desc}
Temperature: {temp_c:.1f} °C (Feels like {feels_c:.1f} °C)
Humidity: {humidity}%"""

# --- Simple CLI entry point ---
def cli_main():
    print('WeatherApp-Py (CLI) — OpenWeatherMap API')
    city = input('Enter city name (e.g. London,uk or Mumbai): ').strip()
    try:
        data = fetch_weather(city)
        print(format_weather(data))
    except Exception as e:
        print('Error:', e)

# --- Tkinter GUI ---
class WeatherAppGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('WeatherApp-Py')
        self.geometry('420x300')
        self.resizable(False, False)
        self.create_widgets()

    def create_widgets(self):
        frm = ttk.Frame(self, padding=12)
        frm.pack(fill='both', expand=True)

        ttk.Label(frm, text='City:', font=('Segoe UI', 10)).grid(column=0, row=0, sticky='w')
        self.city_var = tk.StringVar(value='Mumbai')
        self.entry = ttk.Entry(frm, textvariable=self.city_var, width=30)
        self.entry.grid(column=1, row=0, sticky='w')

        self.fetch_btn = ttk.Button(frm, text='Get Weather', command=self.on_get_weather)
        self.fetch_btn.grid(column=2, row=0, padx=6)

        self.output = tk.Text(frm, width=50, height=10, wrap='word', state='disabled')
        self.output.grid(column=0, row=1, columnspan=3, pady=10)

        ttk.Label(frm, text='API Key').grid(column=0, row=2, sticky='w')
        self.key_var = tk.StringVar(value=os.environ.get('OPENWEATHER_API_KEY',''))
        self.key_entry = ttk.Entry(frm, textvariable=self.key_var, width=30, show='*')
        self.key_entry.grid(column=1, row=2, sticky='w')
        ttk.Button(frm, text='Save Key', command=self.save_key).grid(column=2, row=2, padx=6)

    def on_get_weather(self):
        city = self.city_var.get().strip()
        api_key = self.key_var.get().strip() or None
        if not city:
            messagebox.showwarning('Input required', 'Please enter a city name.')
            return
        try:
            data = fetch_weather(city, api_key=api_key)
            text = format_weather(data)
            self.set_output(text)
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def set_output(self, text):
        self.output.config(state='normal')
        self.output.delete('1.0', tk.END)
        self.output.insert(tk.END, text)
        self.output.config(state='disabled')

    def save_key(self):
        key = self.key_var.get().strip()
        if not key:
            messagebox.showinfo('Info', 'Enter a non-empty API key.')
            return
        # Save to environment variable (only for current process; show instructions)
        messagebox.showinfo('Saved', 'Key saved to this session only. For permanent use, set OPENWEATHER_API_KEY in your OS.')

if __name__ == '__main__':
    # Run GUI by default
    try:
        app = WeatherAppGUI()
        app.mainloop()
    except Exception as e:
        print('GUI not available. Falling back to CLI. Error:', e)
        cli_main()
