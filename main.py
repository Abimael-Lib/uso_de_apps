import schedule  # Para intervalos de tiempo
import pygetwindow as gw  # Para información de ventanas abiertas
import pyautogui  # Para control automatizado de mause y teclado
import pandas as pd  # Guardar los datos en formatos .csv
import time
from datetime import datetime  # Para manejar los tiempos de uso
import atexit


# Detectar cambio de ventana
ventana_anterior = None
ventana_actual = None
df_tiempo = pd.DataFrame(columns=["Ventana", "Inicio", "Fin", "Duración"])

inicio = datetime.now()
while True:
    ventana_actual = gw.getActiveWindow()
    if ventana_actual:
        titulo_actual = ventana_actual.title
    else:
        titulo_actual = "Sin ventana activa"

    # Detectamos cambio de ventana
    if titulo_actual != ventana_anterior:
        fin = datetime.now()
        if ventana_anterior is not None:
            # Guardar tiempo de la ventana anterior
            duracion = fin - inicio
            nueva_fila = pd.DataFrame(
                {
                    "Ventana": ventana_anterior,
                    "Inicio": inicio,
                    "Fin": fin,
                    "Duración": duracion,
                }
            )

            df_tiempo = pd.concat([df_tiempo, nueva_fila], ignore_index=True)
            print(f"Ventana: {ventana_anterior} | Duración: {duracion}")

        # Actualizamos referencia
        ventana_anterior = titulo_actual
        inicio = datetime.now()
        print(f"Cambiamos a: {titulo_actual} | Hora inicio: {inicio}", df_tiempo)

        if datetime.now().hour == 23 and datetime.now().minute == 59:
            df_tiempo.to_csv("tiempo_uso_aplicaciones.csv", index=False)

    time.sleep(1)  # chequea cada segundo


# 1 controlar app
# 2 contar el tiempo
# 3 guardarlo
