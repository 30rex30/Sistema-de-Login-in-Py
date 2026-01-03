import customtkinter as ctk

ctk.set_appearance_mode("dark")

#criação da janela principal
app = ctk.CTk()
app.title("Sistema de Login") # Define o título da janela
app.geometry("300x300") # Define o tamanho da janela

#criação do rótulo
label_usuario = ctk.CTkLabel(app, text="usuário:")
label_usuario.pack(pady=10) # variavel / pady e o espacamento

#criação do campo de entrada
campo_usuario = ctk.CTkEntry(app, placeholder_text="Digite seu usuário")
campo_usuario.pack(pady=10)

label_usuario = ctk.CTkLabel(app, text="senha:")
label_usuario.pack(pady=10)

campo_senha = ctk.CTkEntry(app, placeholder_text="Digite sua senha", show="*")
campo_senha.pack(pady=10)

#butão de login
botao_login = ctk.CTkButton(app, text="Login")
botao_login.pack(pady=20)


label_rex = ctk.CTkLabel(app, text="By: Rex")
label_rex.pack(pady=40)

app.mainloop() # run da aplicação
