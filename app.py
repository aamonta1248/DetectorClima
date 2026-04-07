import tkinter as tk
from tkinter import messagebox

import requests


# Emojis según código de clima de wttr.in (WWO)
CLIMA_EMOJI = {
    "113": "☀️", "116": "⛅", "119": "☁️", "122": "☁️",
    "143": "🌫️", "176": "🌦️", "179": "🌨️", "182": "🌧️",
    "185": "🌧️", "200": "⛈️", "227": "🌨️", "230": "❄️",
    "248": "🌫️", "260": "🌫️", "263": "🌦️", "266": "🌧️",
    "281": "🌧️", "284": "🌧️", "293": "🌦️", "296": "🌧️",
    "299": "🌧️", "302": "🌧️", "305": "🌧️", "308": "🌧️",
    "311": "🌧️", "314": "🌧️", "317": "🌨️", "320": "🌨️",
    "323": "🌨️", "326": "🌨️", "329": "❄️", "332": "❄️",
    "335": "❄️", "338": "❄️", "350": "🌧️", "353": "🌦️",
    "356": "🌧️", "359": "🌧️", "362": "🌨️", "365": "🌨️",
    "368": "🌨️", "371": "❄️", "374": "🌧️", "377": "🌧️",
    "386": "⛈️", "389": "⛈️", "392": "⛈️", "395": "❄️",
}


def buscar_clima():
    ciudad = entry_ciudad.get().strip()
    if not ciudad:
        messagebox.showwarning("Aviso", "Escribe el nombre de una ciudad.")
        return

    url = f"https://wttr.in/{ciudad}?format=j1"

    try:
        resp = requests.get(url, timeout=10, headers={"Accept-Language": "es"})
        resp.raise_for_status()
        data = resp.json()
    except requests.exceptions.ConnectionError:
        messagebox.showerror("Error", "Sin conexión a internet.")
        return
    except requests.exceptions.Timeout:
        messagebox.showerror("Error", "La solicitud tardó demasiado.")
        return
    except Exception:
        messagebox.showerror("Error", f"No se encontró la ciudad «{ciudad}».")
        return

    if "current_condition" not in data:
        messagebox.showerror("Error", f"No se encontró la ciudad «{ciudad}».")
        return

    current = data["current_condition"][0]
    area = data["nearest_area"][0]

    nombre = area["areaName"][0]["value"]
    pais = area["country"][0]["value"]
    temp = current["temp_C"]
    sensacion = current["FeelsLikeC"]
    humedad = current["humidity"]
    viento = current["windspeedKmph"]
    codigo = current["weatherCode"]

    # Descripción en español (si está disponible)
    desc_list = current.get("lang_es", current.get("weatherDesc", []))
    descripcion = desc_list[0]["value"] if desc_list else "—"

    emoji = CLIMA_EMOJI.get(codigo, "🌡️")

    # Actualizar etiquetas
    lbl_ciudad_resultado.config(text=f"{nombre}, {pais}")
    lbl_temp.config(text=f"{temp} °C")
    lbl_sensacion.config(text=f"Sensación: {sensacion} °C")
    lbl_descripcion.config(text=descripcion)
    lbl_humedad.config(text=f"💧 Humedad: {humedad}%")
    lbl_viento.config(text=f"💨 Viento: {viento} km/h")
    lbl_icono.config(text=emoji)


# ── Ventana principal ──────────────────────────────────────────
root = tk.Tk()
root.title("Clima en Tiempo Real")
root.geometry("420x520")
root.resizable(False, False)
root.configure(bg="#1e1e2e")

COLOR_BG = "#1e1e2e"
COLOR_FG = "#cdd6f4"
COLOR_ACCENT = "#89b4fa"
COLOR_ENTRY_BG = "#313244"
FONT_TITLE = ("Segoe UI", 18, "bold")
FONT_NORMAL = ("Segoe UI", 12)
FONT_SMALL = ("Segoe UI", 10)
FONT_TEMP = ("Segoe UI", 42, "bold")

# Título
tk.Label(root, text="🌤  Clima en Tiempo Real", font=FONT_TITLE,
         bg=COLOR_BG, fg=COLOR_ACCENT).pack(pady=(20, 10))

# Frame de búsqueda
frame_busqueda = tk.Frame(root, bg=COLOR_BG)
frame_busqueda.pack(pady=5)

entry_ciudad = tk.Entry(frame_busqueda, font=FONT_NORMAL, width=22,
                        bg=COLOR_ENTRY_BG, fg=COLOR_FG,
                        insertbackground=COLOR_FG, relief="flat")
entry_ciudad.pack(side="left", padx=(0, 8), ipady=6)
entry_ciudad.insert(0, "Buenos Aires")

btn_buscar = tk.Button(frame_busqueda, text="Buscar", font=FONT_NORMAL,
                       bg=COLOR_ACCENT, fg="#1e1e2e", relief="flat",
                       activebackground="#74c7ec", cursor="hand2",
                       command=buscar_clima)
btn_buscar.pack(side="left", ipady=4, ipadx=10)

# Permitir buscar con Enter
root.bind("<Return>", lambda e: buscar_clima())

# ── Resultados ─────────────────────────────────────────────────
frame_resultado = tk.Frame(root, bg=COLOR_BG)
frame_resultado.pack(pady=20, fill="x")

lbl_ciudad_resultado = tk.Label(frame_resultado, text="—", font=("Segoe UI", 16, "bold"),
                                bg=COLOR_BG, fg=COLOR_FG)
lbl_ciudad_resultado.pack()

lbl_icono = tk.Label(frame_resultado, text="", font=("Segoe UI", 50),
                     bg=COLOR_BG, fg=COLOR_FG)
lbl_icono.pack()

lbl_descripcion = tk.Label(frame_resultado, text="", font=FONT_NORMAL,
                           bg=COLOR_BG, fg=COLOR_FG)
lbl_descripcion.pack()

lbl_temp = tk.Label(frame_resultado, text="— °C", font=FONT_TEMP,
                    bg=COLOR_BG, fg=COLOR_ACCENT)
lbl_temp.pack(pady=(5, 0))

lbl_sensacion = tk.Label(frame_resultado, text="", font=FONT_SMALL,
                         bg=COLOR_BG, fg="#a6adc8")
lbl_sensacion.pack()

# Frame para humedad y viento lado a lado
frame_detalles = tk.Frame(frame_resultado, bg=COLOR_BG)
frame_detalles.pack(pady=15)

lbl_humedad = tk.Label(frame_detalles, text="", font=FONT_NORMAL,
                       bg=COLOR_BG, fg=COLOR_FG)
lbl_humedad.pack(side="left", padx=20)

lbl_viento = tk.Label(frame_detalles, text="", font=FONT_NORMAL,
                      bg=COLOR_BG, fg=COLOR_FG)
lbl_viento.pack(side="left", padx=20)

# Crédito
tk.Label(root, text="Datos de wttr.in", font=("Segoe UI", 8),
         bg=COLOR_BG, fg="#585b70").pack(side="bottom", pady=10)

root.mainloop()
