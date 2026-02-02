import customtkinter as ctk
import os
import json

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Painel de Controle - IA Trader Pro")
        self.geometry("400x480")

        self.label = ctk.CTkLabel(self, text="IA TRADER PRO v1.0", font=("Roboto", 22, "bold"))
        self.label.pack(pady=20)

        # Campos de entrada
        self.token = ctk.CTkEntry(self, placeholder_text="Token do Telegram", width=300)
        self.token.pack(pady=10)

        self.chat_id = ctk.CTkEntry(self, placeholder_text="Seu ID do Telegram", width=300)
        self.chat_id.pack(pady=10)

        self.lote = ctk.CTkEntry(self, placeholder_text="Quantidade de Ações", width=300)
        self.lote.pack(pady=10)
        self.lote.insert(0, "100") # Padrão

        # Botão Ligar
        self.btn_ligar = ctk.CTkButton(self, text="LIGAR ROBÔ", command=self.salvar_e_ligar, fg_color="green", hover_color="darkgreen")
        self.btn_ligar.pack(pady=30)

        self.status_label = ctk.CTkLabel(self, text="Status: Aguardando...", text_color="gray")
        self.status_label.pack()

    def salvar_e_ligar(self):
        # ESTA É A PARTE QUE ESTAVA FALTANDO:
        configuracoes = {
            "ativo": "PETR4",
            "lote": float(self.lote.get()),
            "token": self.token.get(),
            "chat_id": self.chat_id.get()
        }

        # Salva o arquivo na mesma pasta do projeto
        with open('config.json', 'w') as f:
            json.dump(configuracoes, f)

        self.status_label.configure(text="Sincronizado! Iniciando...", text_color="green")
        
        # Abre o robô de verdade
        os.system(f"start cmd /k python robo_operador_automatico.py")

if __name__ == "__main__":
    app = App()
    app.mainloop()