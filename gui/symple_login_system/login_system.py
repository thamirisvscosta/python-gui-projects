import customtkinter as ctk
import os
from dotenv import load_dotenv

# Carrega as configurações do "cofre"
load_dotenv()

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Login Simples")
        self.geometry("300x500")
        
        self.login_page_option = ctk.CTkButton(master = self, text='Login' , font=('Bold', 20), 
                                          text_color='white',width= 120, height = 40, 
                                          corner_radius=10, border_width=2, 
                                          border_color='white', hover=False, command=lambda: self.switch_option(switch_to='login') )
        
        self.login_page_option.place(x=25, y=40)
        
        self.signup_page_option = ctk.CTkButton(master = self, text='Signup' , font=('Bold', 20), 
                                          text_color='black', fg_color='white',width= 120, 
                                          height = 40, corner_radius=10, border_width=2, 
                                          border_color='white', hover=False ,command=lambda: self.switch_option(switch_to='signup'))
        
        self.signup_page_option.place(x=155, y=40)
        
        self.page_frame = ctk.CTkFrame(self, width=250,height=370, corner_radius=10)
        
        self.page_frame.place(x=25, y=110)      
        
        self.login_page()
        self.signup_page()
        
        # Exemplo de como usar a variável carregada
        #self.db_user = os.getenv("DB_USER")
        
        #self.label = ctk.CTkLabel(self, text=f"Bem-vindo, {self.db_user}!")
        #self.label.pack(pady=20)

    def switch_option(self,switch_to):
       if switch_to == 'login':
           
            self.signup_page_option.configure(fg_color='white', text_color='black')
            self.login_page_option.configure(fg_color='#1F6AA5',text_color='white')
        
            for self.widgets in self.page_frame.winfo_children():
                self.widgets.destroy()
            self.login_page() 
           
           
       else:
           self.login_page_option.configure(fg_color='white', text_color='black')
           self.signup_page_option.configure(fg_color='#1F6AA5', text_color='white')
           
           for self.widgets in self.page_frame.winfo_children():
                self.widgets.destroy()
           self.signup_page() 
    
    def login_page(self):
        self.heading_lb = ctk.CTkLabel(self.page_frame, text='Login Page', font=('Bold',30))  
        self.heading_lb.place(x=50, y=10)       
        
        self.email_entry = ctk.CTkEntry(self.page_frame, width=230, height=35, placeholder_text='Email Address', 
                                        border_color='#3B8ED0', border_width=2,corner_radius=10)     
        self.email_entry.place(x=10 , y=80)

        self.password_entry = ctk.CTkEntry(self.page_frame, width=230, height=35, placeholder_text='Password', 
                                        border_color='#3B8ED0', border_width=2,corner_radius=10)     
        self.password_entry.place(x=10 , y=150)
        
        self.login_btn = ctk.CTkButton(self.page_frame, text='Login', font=('Bold',20), width=200, 
                                       height=40, text_color='white',corner_radius=10, hover=False)
        self.login_btn.place(x=25, y=230)
    
    def signup_page(self):
        self.heading_lb = ctk.CTkLabel(self.page_frame, text='Signup Page', font=('Bold',30))  
        self.heading_lb.place(x=40, y=10)
        
        self.email_entry = ctk.CTkEntry(self.page_frame, width=230, height=35, placeholder_text='Email Address', 
                                        border_color='#3B8ED0', border_width=2,corner_radius=10)     
        self.email_entry.place(x=10 , y=80)

        self.password_entry = ctk.CTkEntry(self.page_frame, width=230, height=35, placeholder_text='Password', 
                                        border_color='#3B8ED0', border_width=2,corner_radius=10)     
        self.password_entry.place(x=10 , y=150)
        
        self.confirm_password_entry = ctk.CTkEntry(self.page_frame, width=230, height=35, placeholder_text='Confirm Password', 
                                        border_color='#3B8ED0', border_width=2,corner_radius=10)     
        self.confirm_password_entry.place(x=10 , y=220)
        
        self.signup_btn = ctk.CTkButton(self.page_frame, text='Sign Up', font=('Bold',20), width=200, 
                                       height=40, text_color='white',corner_radius=10, hover=False)
        self.signup_btn.place(x=25, y=300)

if __name__ == "__main__":
    app = App()
    app.mainloop()
