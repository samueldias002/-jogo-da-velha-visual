import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Jogo da Velha")
root.configure(bg="white")
root.geometry("430x500")
root.resizable(False, False)

jogador_atual = "X"
placar_x = 0
placar_o = 0
tema_var = tk.StringVar(value="claro")

frame_tema = tk.Frame(root, bg="white")
frame_tema.pack(padx=10, pady=5, fill="x")
label_tema = tk.Label(frame_tema, text="Tema:", font=("Arial", 12), bg="white")
label_tema.pack(side="left")
radio_claro = tk.Radiobutton(frame_tema, text="Claro", font=("Arial", 12), variable=tema_var, value="claro", command=lambda: mudar_tema(), bg="white", fg="#FFA500")
radio_claro.pack(side="left", padx=5)
radio_escuro = tk.Radiobutton(frame_tema, text="Escuro", font=("Arial", 12), variable=tema_var, value="escuro", command=lambda: mudar_tema(), bg="white", fg="#FFA500")
radio_escuro.pack(side="left")

frame_x_o = tk.Frame(root, bg="white")
frame_x_o.pack(padx=10, pady=5, fill="x")
label_x = tk.Label(frame_x_o, text=f"Jogador X: {placar_x}", font=("Arial", 12), bg="white")
label_x.pack(side="left", expand=True)
label_o = tk.Label(frame_x_o, text=f"Jogador O: {placar_o}", font=("Arial", 12), bg="white")
label_o.pack(side="left", expand=True)

botoes = [[None for _ in range(3)] for _ in range(3)]

def verificar_vencedor():
    global placar_x, placar_o
    for i in range(3):
        if botoes[i][0]["text"] == botoes[i][1]["text"] == botoes[i][2]["text"] != "":
            vencedor = botoes[i][0]["text"]
            atualizar_placar(vencedor)
            messagebox.showinfo("Fim de jogo", f"Jogador {vencedor} venceu!")
            resetar_tabuleiro()
            return True
    for j in range(3):
        if botoes[0][j]["text"] == botoes[1][j]["text"] == botoes[2][j]["text"] != "":
            vencedor = botoes[0][j]["text"]
            atualizar_placar(vencedor)
            messagebox.showinfo("Fim de jogo", f"Jogador {vencedor} venceu!")
            resetar_tabuleiro()
            return True
    if botoes[0][0]["text"] == botoes[1][1]["text"] == botoes[2][2]["text"] != "":
        vencedor = botoes[0][0]["text"]
        atualizar_placar(vencedor)
        messagebox.showinfo("Fim de jogo", f"Jogador {vencedor} venceu!")
        resetar_tabuleiro()
        return True
    if botoes[0][2]["text"] == botoes[1][1]["text"] == botoes[2][0]["text"] != "":
        vencedor = botoes[0][2]["text"]
        atualizar_placar(vencedor)
        messagebox.showinfo("Fim de jogo", f"Jogador {vencedor} venceu!")
        resetar_tabuleiro()
        return True
    return False

def verificar_empate():
    for i in range(3):
        for j in range(3):
            if botoes[i][j]["text"] == "":
                return False
    messagebox.showinfo("Fim de jogo", "Empate!")
    resetar_tabuleiro()
    return True

def atualizar_placar(vencedor):
    global placar_x, placar_o
    if vencedor == "X":
        placar_x += 1
        label_x.config(text=f"Jogador X: {placar_x}")
    else:
        placar_o += 1
        label_o.config(text=f"Jogador O: {placar_o}")

def clique(i, j):
    global jogador_atual
    if botoes[i][j]["text"] == "":
        botoes[i][j].config(text=jogador_atual)
        if not verificar_vencedor():
            verificar_empate()
        jogador_atual = "O" if jogador_atual == "X" else "X"
        root.title(f"Jogo da Velha - Vez do {jogador_atual}")

def resetar_tabuleiro():
    global jogador_atual
    for i in range(3):
        for j in range(3):
            botoes[i][j].config(text="")
    jogador_atual = "X"
    root.title(f"Jogo da Velha - Vez do {jogador_atual}")

def reiniciar_partida():
    resetar_tabuleiro()

def zerar():
    global placar_x, placar_o
    placar_x = 0
    placar_o = 0
    label_x.config(text=f"Jogador X: {placar_x}")
    label_o.config(text=f"Jogador O: {placar_o}")

def mostrar_mensagem(titulo, texto):
    messagebox.showinfo(titulo, texto)

def mensagem():
    mostrar_mensagem("Créditos", "Desenvolvido por Samuel Gonçalves Dias\n\nInstituição: Senac Jessé Freire")

def mudar_tema():
    if tema_var.get() == "claro":
        root.configure(bg="#f0f0f0")
        frame.configure(bg="#f0f0f0")
        frame_tema.configure(bg="#f0f0f0")
        frame_x_o.configure(bg="#f0f0f0")
        frame_bt_extras.configure(bg="#f0f0f0")
        label_tema.configure(bg="#f0f0f0", fg="black")
        label_x.configure(bg="#f0f0f0", fg="black")
        label_o.configure(bg="#f0f0f0", fg="black")
        radio_claro.configure(bg="#f0f0f0", fg="#000000")
        radio_escuro.configure(bg="#f0f0f0", fg="#000000")
        btn_reiniciar.configure(bg="#f0f0f0")
        btn_zerar_placar.configure(bg="#f0f0f0")
        btn_creditos.configure(bg="#f0f0f0")
        for i in range(3):
            for j in range(3):
                botoes[i][j].configure(bg="#ffffff", fg="black")
    else:
        # Dark theme
        root.configure(bg="#333333")
        frame.configure(bg="#333333")
        frame_tema.configure(bg="#333333")
        frame_x_o.configure(bg="#333333")
        frame_bt_extras.configure(bg="#333333")
        label_tema.configure(bg="#333333", fg="white")
        label_x.configure(bg="#333333", fg="white")
        label_o.configure(bg="#333333", fg="white")
        radio_claro.configure(bg="#333333", fg="#FFFFFF")
        radio_escuro.configure(bg="#333333", fg="#FFFFFF")
        btn_reiniciar.configure(bg="#333333")
        btn_zerar_placar.configure(bg="#333333")
        btn_creditos.configure(bg="#333333")
        for i in range(3):
            for j in range(3):
                botoes[i][j].configure(bg="#555555", fg="white")

frame = tk.Frame(root, bg="white")
frame.pack(expand=True, fill="both", padx=10, pady=10)

for i in range(3):
    frame.grid_rowconfigure(i, weight=1)
    frame.grid_columnconfigure(i, weight=1)

for i in range(3):
    for j in range(3):
        botoes[i][j] = tk.Button(frame, text="", font=("Helvetica", 32), bg="#ffffff", command=lambda x=i, y=j: clique(x, y))
        botoes[i][j].grid(row=i, column=j, padx=5, pady=5, sticky="nsew")

frame_bt_extras = tk.Frame(root, bg="white")
frame_bt_extras.pack(expand=True, fill="x", pady=10)

btn_reiniciar = tk.Button(frame_bt_extras, text="Reiniciar Partida", font=("Arial", 12), command=reiniciar_partida, width=15, fg="#1D11C2")
btn_reiniciar.pack(side="left")
btn_zerar_placar = tk.Button(frame_bt_extras, text="Zerar Placar", font=("Arial", 12), command=zerar, width=15, fg="#F30808")
btn_zerar_placar.pack(side="left")
btn_creditos = tk.Button(frame_bt_extras, text="Créditos", font=("Arial", 12), command=mensagem, width=15, fg="#46F73C")
btn_creditos.pack(side="left")

root.mainloop()