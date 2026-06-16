import tkinter as tk

def calcular_IMC():
    peso1 = float(campo_peso.get())
    altura1 = float(campo_altura.get())

    IMC = (peso1 / (altura1 * altura1))

    resultado_I.config(text=f"Resultado: {IMC:.2f}")
    
    if (IMC < 18.5):
        classific = "abaixo da media"
    elif (IMC < 24.9):
        classific = "peso ideal"
    elif (IMC < 29.9):
        classific = "sobrepeso"
    elif (IMC < 34.9):
        classific = "obesidade grau I"
    elif (IMC < 39.9):
        classific = "obesidade grau II"
    else:
        classific = "obesidade grau III" 
        
    resultado_IC.config(text=f"Resultado: {classific}")

root = tk.Tk()
root.title("calcular IMC")
root.geometry("800x650")

texto_peso = tk.Label(root, text="digite um peso: ")
texto_peso.pack(pady=10)

campo_peso = tk.Entry(root)
campo_peso.pack()

texto_altura = tk.Label(root, text="digite uma altura: ")
texto_altura.pack(pady=10)

campo_altura = tk.Entry(root)
campo_altura.pack()

botao_altura = tk.Button(root, text="confirmar", command= calcular_IMC)
botao_altura.pack(pady=15)

resultado_I = tk.Label(root)
resultado_I.pack(pady=5)

resultado_IC = tk.Label(root)
resultado_IC.pack(pady=5)


root.mainloop()