import tkinter
import tkinter.messagebox
import customtkinter
from tkinter import ttk, END
import src.utils as utils
import src.show as show

customtkinter.set_appearance_mode("Dark")
customtkinter.set_default_color_theme("blue")


class App(customtkinter.CTk):
    

    def __init__(self):
        super().__init__()
        WIDTH = 1920
        HEIGHT = 1080
        utils.create_database()
        show.Sell_Page(self)
        
        self.on_closing = None
        self.var = customtkinter.StringVar(self)
        self.title("Poke Collector Manager")
        self.iconbitmap('Images/PokeBall.ico')
        
        show.center_window(self)
        #self.geometry(f"{WIDTH}x{HEIGHT}")
        self.resizable(False, False)
        self.protocol("WM_DELETE_WINDOW", self.close_app)  # chiama .close_app() quando l'app viene chiusa

        

        
    def close_app(self):
        """Chiude l'applicazione correttamente"""
        self.destroy()

    


if __name__ == "__main__":
    app = App()
    app.mainloop()
