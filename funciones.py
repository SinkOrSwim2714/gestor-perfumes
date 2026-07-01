import json
import os

def cargar_datos():
    if not os.path.exists("perfumes.json"):
        with open("perfumes.json", "w", encoding="utf-8") as archivo:
            json.dump({}, archivo, indent=4)

    with open("perfumes.json", "r", encoding="utf-8") as archivo:
        return json.load(archivo)
    
def guardar_datos(perfumes):
    with open("perfumes.json", "w", encoding="utf-8") as archivo:
        json.dump(perfumes, archivo, indent=4, ensure_ascii=False)

def calcular_ganancia(costo, venta):
    return round(((venta - costo) / costo) * 100)

def formato_pesos(numero):
    return f"${numero:,.0f}".replace(",", ".")
