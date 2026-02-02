import customtkinter as ctk
import os
import json

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Painel de Controle - IA Trader Pro")
        self.geometry("400x550") # Aumentei um pouco a altura

        self.label = ctk.CTkLabel(self, text="IA TRADER PRO v1.0", font=("Roboto", 22, "bold"))
        self.label.pack(pady=20)

        # CAMPO DO ATIVO (Adicionado de volta!)
        self.label_ativo = ctk.CTkLabel(self, text="Símbolo do Ativo (ex: PBR ou PETR4):")
        self.label_ativo.pack()
        self.ativo = ctk.CTkEntry(self, placeholder_text="Digite o Ativo", width=300)
        self.ativo.pack(pady=5)
        self.ativo.insert(0, "PBR") 

        # Campo: Lote
        self.label_lote = ctk.CTkLabel(self, text="Quantidade (Lote):")
        self.label_lote.pack()
        self.lote = ctk.CTkEntry(self, placeholder_text="Quantidade", width=300)
        self.lote.pack(pady=5)
        self.lote.insert(0, "100")

        # Campo: Telegram Token
        self.label_token = ctk.CTkLabel(self, text="Token do Telegram:")
        self.label_token.pack()
        self.token = ctk.CTkEntry(self, placeholder_text="Cole seu Token", width=300)
        self.token.pack(pady=5)

        # Campo: Telegram ID
        self.label_id = ctk.CTkLabel(self, text="Seu ID do Telegram:")
        self.label_id.pack()
        self.chat_id = ctk.CTkEntry(self, placeholder_text="Cole seu ID", width=300)
        self.chat_id.pack(pady=5)

        # Botão Ligar
        self.btn_ligar = ctk.CTkButton(self, text="LIGAR ROBÔ", command=self.salvar_e_ligar, fg_color="green", hover_color="darkgreen")
        self.btn_ligar.pack(pady=30)

        self.status_label = ctk.CTkLabel(self, text="Status: Aguardando...", text_color="gray")
        self.status_label.pack()

    def salvar_e_ligar(self):
        try:
            configuracoes = {
                "ativo": self.ativo.get().upper(), # Pega o que você digitar (PBR ou PETR4)
                "lote": float(self.lote.get()),
                "token": self.token.get(),
                "chat_id": self.chat_id.get()
            }

            with open('config.json', 'w') as f:
                json.dump(configuracoes, f)

            self.status_label.configure(text="Sincronizado! Iniciando...", text_color="green")
            os.system(f"start cmd /k python robo_operador_automatico.py")
        except Exception as e:
            self.status_label.configure(text=f"Erro: {e}", text_color="red")

if __name__ == "__main__":
    app = App()
    app.mainloop()