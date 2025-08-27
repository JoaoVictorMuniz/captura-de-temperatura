from openpyxl import Workbook, load_workbook
from datetime import datetime
import os

FILE_NAME = "historico_temperatura.xlsx"

def save_data(temperature, humidity):
    if os.path.exists(FILE_NAME):
        wb = load_workbook(FILE_NAME)
        sheet = wb.active
    else:
        wb = Workbook()
        sheet = wb.active
        sheet.append(["Data/Hora", "Temperatura", "Umidade"])

    # Salva dados com timestamp
    sheet.append([datetime.now().strftime("%d/%m/%Y %H:%M:%S"), temperature, humidity])
    wb.save(FILE_NAME)
