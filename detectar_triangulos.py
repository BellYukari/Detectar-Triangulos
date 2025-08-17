import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
import subprocess

# Función para detectar triángulos
def detectar_triangulos(imagen_path):
    img = cv2.imread(imagen_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)

    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours:
        approx = cv2.approxPolyDP(cnt, 0.02 * cv2.arcLength(cnt, True), True)
        
        if len(approx) == 3:  # Verificamos que tenga 3 lados
            lados = []
            for i in range(3):
                p1 = approx[i][0]
                p2 = approx[(i+1) % 3][0]
                lado = np.linalg.norm(p1 - p2)
                lados.append(lado)
            
            a, b, c = sorted(lados)
            perimetro = sum(lados)

            if np.isclose(a, b) and np.isclose(b, c):
                tipo = "Equilátero"
            elif np.isclose(a, b) or np.isclose(b, c) or np.isclose(a, c):
                tipo = "Isósceles"
            else:
                tipo = "Escaleno"

            guardar_en_bd(tipo, 3, perimetro)

# Función para guardar en la base de datos usando shell script
def guardar_en_bd(tipo, num_lados, perimetro):
    comando = f"./guardar_triangulos.sh '{tipo}' {num_lados} {perimetro}"
    subprocess.run(comando, shell=True)

# Función para cargar una imagen
def cargar_imagen():
    archivo = filedialog.askopenfilename(filetypes=[("Imágenes", "*.jpg *.png *.jpeg")])
    if archivo:
        detectar_triangulos(archivo)
        messagebox.showinfo("Resultados", "Los triángulos han sido detectados y almacenados en la base de datos.")

# Interfaz gráfica con Tkinter
root = tk.Tk()
root.title("Detección de Triángulos")

btn_cargar = tk.Button(root, text="Cargar Imagen", command=cargar_imagen)
btn_cargar.pack(pady=20)

root.mainloop()
