import tkinter as tk
from tkinter import messagebox
import serial
import time

arduino_port = "COM13"
baud_rate = 9600
arduino = None

def conectar():
    global arduino
    try:
        arduino = serial.Serial(arduino_port, baud_rate)
        time.sleep(2)
        lbConection.config(text="Estado: Conectado", fg="green")
        messagebox.showinfo("Conexion", "Conexion establecida con Arduino.")
    except serial.SerialException:
        messagebox.showerror("Error", "No se pudo conectar al Arduino. Verifique el puerto.")
    except Exception as e:
        messagebox.showerror("Error", f"Error inesperado: {str(e)}")

def desconectar():
    global arduino
    if arduino and arduino.is_open:
        arduino.close()
        lbConection.config(text="Estado: Desconectado", fg="red")
        messagebox.showinfo("Conexion", "Conexion terminada.")
    else:
        messagebox.showwarning("Advertencia", "No hay conexion activa.")

def enviar_comando(comando, nombre_comando):
    global arduino
    if arduino and arduino.is_open:
        try:
            arduino.write(comando.encode())
            print(f"Comando enviado: {comando} - {nombre_comando}")
            lbEstado.config(text=f"Ultimo comando: {nombre_comando}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo enviar el comando: {str(e)}")
    else:
        messagebox.showwarning("Advertencia", "Conectese al Arduino primero.")

root = tk.Tk()
root.title("Control Arduino con LCD - Practica LCD")
root.geometry("350x500")
root.resizable(False, False)

tk.Label(root, text="SISTEMA DE CONTROL ARDUINO", font=("Arial", 14, "bold"), fg="blue").pack(pady=10)
tk.Label(root, text="LED + Servo + LCD I2C", font=("Arial", 10), fg="gray").pack(pady=5)

frame_conexion = tk.LabelFrame(root, text="Estado de Conexion", font=("Arial", 10, "bold"), padx=10, pady=5)
frame_conexion.pack(pady=10, padx=20, fill="x")

lbConection = tk.Label(frame_conexion, text="Estado: Desconectado", fg="red", font=("Arial", 11))
lbConection.pack(pady=5)

frame_led = tk.LabelFrame(root, text="Control de LED", font=("Arial", 10, "bold"), padx=10, pady=5)
frame_led.pack(pady=10, padx=20, fill="x")

tk.Button(frame_led, text="ENCENDER LED", command=lambda: enviar_comando('b', "LED Encendido"),
          bg="#98EE90", fg="black", font=("Arial", 10, "bold"), width=20, height=2).pack(pady=5)
tk.Button(frame_led, text="APAGAR LED", command=lambda: enviar_comando('a', "LED Apagado"),
          bg="#FF6B6B", fg="black", font=("Arial", 10, "bold"), width=20, height=2).pack(pady=5)

frame_servo = tk.LabelFrame(root, text="Control de Servomotor", font=("Arial", 10, "bold"), padx=10, pady=5)
frame_servo.pack(pady=10, padx=20, fill="x")

tk.Button(frame_servo, text="INICIAR SERVO", command=lambda: enviar_comando('d', "Servo en movimiento"),
          bg="#87CEEB", fg="black", font=("Arial", 10, "bold"), width=20, height=2).pack(pady=5)
tk.Button(frame_servo, text="DETENER SERVO", command=lambda: enviar_comando('c', "Servo detenido"),
          bg="#FFD700", fg="black", font=("Arial", 10, "bold"), width=20, height=2).pack(pady=5)

frame_conexion_btns = tk.LabelFrame(root, text="Conexion Serial", font=("Arial", 10, "bold"), padx=10, pady=5)
frame_conexion_btns.pack(pady=10, padx=20, fill="x")

tk.Button(frame_conexion_btns, text="CONECTAR", command=conectar,
          bg="#4CAF50", fg="white", font=("Arial", 10, "bold"), width=20, height=2).pack(pady=5)
tk.Button(frame_conexion_btns, text="DESCONECTAR", command=desconectar,
          bg="#f44336", fg="white", font=("Arial", 10, "bold"), width=20, height=2).pack(pady=5)

frame_info = tk.LabelFrame(root, text="Informacion", font=("Arial", 10, "bold"), padx=10, pady=5)
frame_info.pack(pady=10, padx=20, fill="x")

lbEstado = tk.Label(frame_info, text="Ultimo comando: Ninguno", font=("Arial", 9), fg="gray")
lbEstado.pack(pady=5)

tk.Label(frame_info, text="Puerto: " + arduino_port, font=("Arial", 8), fg="gray").pack()
tk.Label(frame_info, text="Baud rate: " + str(baud_rate), font=("Arial", 8), fg="gray").pack()

tk.Label(root, text="Instrucciones:\n1. Conecte el Arduino\n2. Presione los botones para controlar",
         font=("Arial", 8), fg="gray", justify="center").pack(pady=10)

root.mainloop()
