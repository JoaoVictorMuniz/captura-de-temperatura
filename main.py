import tkinter as tk
from scraper import get_weather
from excel_manager import save_data
from tkinter import messagebox

def fetch_data():

    temp, humidity = get_weather()
    if temp and humidity:
        save_data(temp, humidity)
        messagebox.showinfo("Sucesso", f"Dados salvos!\nTemperatura: {temp}\nUmidade: {humidity}")
    else:
        messagebox.showerror("Erro", "Não foi possível capturar os dados.")

# Interface Tkinter
root = tk.Tk()
root.title("Captador de Temperatura - São Paulo")
root.geometry("300x200")

label = tk.Label(root, text="Clique para buscar a previsão", font=("Arial", 12))
label.pack(pady=20)

btn = tk.Button(root, text="Buscar previsão", command=fetch_data, font=("Arial", 12), bg="lightblue")
btn.pack(pady=10)

root.mainloop()
