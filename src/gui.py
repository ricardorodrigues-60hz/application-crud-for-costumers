import customtkinter as ctk

# Configurações de aparência
ctk.set_appearance_mode("light") 
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Admin Panel - Customers")
        self.geometry("1100x600")

        # Configuração de Grid do Layout Principal (1 linha, 2 colunas)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- SIDEBAR (Menu Lateral) ---
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#1a1c2c")
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="Admin Panel", font=ctk.CTkFont(size=20, weight="bold"), text_color="white")
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 40))

        self.btn_dash = self.create_sidebar_button("Dashboard", "home")
        self.btn_dash.grid(row=1, column=0, padx=20, pady=10)

        self.btn_cust = self.create_sidebar_button("Customers", "users", active=True)
        self.btn_cust.grid(row=2, column=0, padx=20, pady=10)

        self.btn_analyt = self.create_sidebar_button("Analytics", "bar-chart")
        self.btn_analyt.grid(row=3, column=0, padx=20, pady=10)

        # --- MAIN CONTENT (Conteúdo Principal) ---
        self.main_content = ctk.CTkFrame(self, fg_color="#f5f6fa", corner_radius=0)
        self.main_content.grid(row=0, column=1, sticky="nsew", padx=40, pady=20)
        self.main_content.grid_columnconfigure(0, weight=1)

        # Header: Título + Botão Add
        self.header_frame = ctk.CTkFrame(self.main_content, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        self.header_frame.grid_columnconfigure(0, weight=1)

        self.title_label = ctk.CTkLabel(self.header_frame, text="Customers", font=ctk.CTkFont(size=26, weight="bold"))
        self.title_label.grid(row=0, column=0, sticky="w")

        self.add_btn = ctk.CTkButton(self.header_frame, text="+ ADD Customer", font=ctk.CTkFont(weight="bold"), height=40)
        self.add_btn.grid(row=0, column=1, sticky="e")

        # --- TABELA DE CLIENTES ---
        self.table_frame = ctk.CTkFrame(self.main_content, fg_color="white", corner_radius=10)
        self.table_frame.grid(row=1, column=0, sticky="nsew")
        self.table_frame.grid_columnconfigure((0,1,2,3,4), weight=1)

        # Cabeçalho da Tabela
        headers = ["First Name", "Last Name", "Email", "CPF", "Actions"]
        for i, header in enumerate(headers):
            lbl = ctk.CTkLabel(self.table_frame, text=header, font=ctk.CTkFont(weight="bold"), text_color="gray")
            lbl.grid(row=0, column=i, padx=10, pady=15)

        # Dados (Mock)
        customers = [
            ("João", "Silva", "joao.silva@email.com", "123.456.789-00"),
            ("Maria", "Santos", "maria.santos@email.com", "987.654.321-00"),
            ("Pedro", "Oliveira", "pedro.oliveira@email.com", "456.789.123-00")
        ]

        for r, data in enumerate(customers, start=1):
            # Linha separadora (opcional para estética)
            for c, value in enumerate(data):
                val_lbl = ctk.CTkLabel(self.table_frame, text=value)
                val_lbl.grid(row=r, column=c, padx=10, pady=10)
            
            # Botões de Ação (Edit/Delete)
            action_frame = ctk.CTkFrame(self.table_frame, fg_color="transparent")
            action_frame.grid(row=r, column=4)
            
            edit_btn = ctk.CTkButton(action_frame, text="✎", width=30, fg_color="transparent", text_color="#3b8ed0", hover_color="#e0e0e0")
            edit_btn.pack(side="left", padx=2)
            
            del_btn = ctk.CTkButton(action_frame, text="🗑", width=30, fg_color="transparent", text_color="#e74c3c", hover_color="#fdedec")
            del_btn.pack(side="left", padx=2)

    def create_sidebar_button(self, text, icon, active=False):
        # Como o CustomTkinter não carrega ícones nativos automaticamente, 
        # definimos cores diferentes para o botão ativo.
        bg = "#2563eb" if active else "transparent"
        return ctk.CTkButton(self.sidebar_frame, text=text, fg_color=bg, 
                             anchor="w", height=40, corner_radius=8,
                             hover_color="#33364d" if not active else None)

if __name__ == "__main__":
    app = App()
    app.mainloop()