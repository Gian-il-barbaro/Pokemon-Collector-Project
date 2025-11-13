import tkinter
import tkinter.messagebox
import customtkinter
import src.utils as utils
from tkinter import END, font as tkfont
from tkinter import ttk

global_height=360
global_width=620

"""---------- Funzione di resize della tabella principale. -----------"""
def simple_resize_treeview_columns(table, data, char_width=8, padding=20):
    """
    Versione semplificata di auto-resize basata su caratteri (fallback).
    Calcola la larghezza moltiplicando il numero di caratteri per la larghezza media.
    
    Args:
        table: il widget Treeview
        data: lista di tuple con i dati
        char_width: larghezza media di un carattere in pixel (default 8)
        padding: spazio aggiuntivo (default 20)
    """
    columns = table['columns']
    
    for idx, col in enumerate(columns):
        # Larghezza heading
        heading_text = table.heading(col, 'text')
        max_chars = len(heading_text) if heading_text else 5
        
        # Larghezza dati
        if data:
            for row in data:
                if idx < len(row):
                    row_chars = len(str(row[idx]))
                    max_chars = max(max_chars, row_chars)
        
        # Calcola larghezza in pixel
        final_width = max(80, (max_chars * char_width) + padding)
        table.column(col, width=final_width)

"""---------- Funzione di ricarica della tabella principale. -----------"""
def reload_table(self):
    """Ricarica la tabella con i dati dal database."""
    rows = utils.fetch_cards()
    
    # Pulisci la tabella
    self.table.delete(*self.table.get_children())
    
    # Inserisci i dati
    for row in rows:
        self.table.insert(parent='', index ='end', text='', iid=row[0],
                          values=(row[1], row[2], row[3], row[4], row[5], row[6]))
    
    # Auto-ridimensiona le colonne usando il metodo semplice
    simple_resize_treeview_columns(self.table, rows, char_width=9, padding=30)

"""---------- Finestra per aggiungere una carta. -----------"""
def Add_card_page(self):
    add_item_menu = customtkinter.CTkToplevel(self)
    add_item_menu.title("Aggiungi Carta")
    
    add_item_menu.after(200, lambda: add_item_menu.iconbitmap('Images/plus.ico'))
    center_window(add_item_menu)
    add_item_menu.resizable(False, False)

    # 🔹 Questi servono per centrare il frame principale nella finestra
    add_item_menu.grid_columnconfigure(0, weight=1)
    add_item_menu.grid_rowconfigure(0, weight=1)

    # Frame principale
    main_add_frame = customtkinter.CTkFrame(master=add_item_menu, corner_radius=10, height=240, width=320)
    main_add_frame.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)

    # 🔹 Qui sta la parte che ti mancava!
    # Diciamo a Tkinter che la colonna 0 del frame può espandersi e centrare i widget
    main_add_frame.grid_columnconfigure(0, weight=1)
    for i in range(10):  # 10 righe, una per ogni widget
        main_add_frame.grid_rowconfigure(i, weight=0)

    add_item_menu.grab_set()  # finestra modale

    #id carta
    Card_id_Label = customtkinter.CTkLabel(main_add_frame, text="ID Carta", font=("Roboto Medium", -16))
    Card_id_Label.grid(row=0, column=0, padx=20, pady=(40, 5), sticky="n")
    Card_id_Entry = customtkinter.CTkEntry(main_add_frame, width=160, height=45, border_width=2, corner_radius=10)
    Card_id_Entry.grid(row=1, column=0, padx=20, pady=0)

    # Nome carta
    Card_Name_Label = customtkinter.CTkLabel(main_add_frame, text="Nome Pokémon", font=("Roboto Medium", -16))
    Card_Name_Label.grid(row=2, column=0, padx=20, pady=(40, 5), sticky="n")

    Card_Name_Entry = customtkinter.CTkEntry(main_add_frame, width=160, height=45, border_width=2, corner_radius=10)
    Card_Name_Entry.grid(row=3, column=0, padx=20, pady=0)

    # Espansione
    Expansion_Label = customtkinter.CTkLabel(main_add_frame, text="Espansione", font=("Roboto Medium", -16))
    Expansion_Label.grid(row=4, column=0, padx=20, pady=(15, 5), sticky="n")

    expansions = [""] + utils.fetch_expansions()
    Expansion_ComboBox = customtkinter.CTkComboBox(main_add_frame,
        values=expansions,
        button_color="#565b5e",
        fg_color="#343638",
        button_hover_color="#3484F0",
        corner_radius=10
    )
    Expansion_ComboBox.grid(row=5, column=0, padx=20, pady=(0, 5))
    Expansion_ComboBox.set(expansions[0])

    # Valori numerici
    Buy_Value_Label = customtkinter.CTkLabel(main_add_frame, text="Valore di Acquisto", font=("Roboto Medium", -16))
    Buy_Value_Label.grid(row=6, column=0, padx=20, pady=(15, 5), sticky="n")

    Buy_Value_Entry = customtkinter.CTkEntry(main_add_frame, width=160, height=45, border_width=2, corner_radius=10)
    Buy_Value_Entry.grid(row=7, column=0, padx=20, pady=0)

    Actual_Value_Label = customtkinter.CTkLabel(main_add_frame, text="Valore Attuale", font=("Roboto Medium", -16))
    Actual_Value_Label.grid(row=8, column=0, padx=20, pady=(15, 5), sticky="n")

    Actual_Value_Entry = customtkinter.CTkEntry(main_add_frame, width=160, height=45, border_width=2, corner_radius=10)
    Actual_Value_Entry.grid(row=9, column=0, padx=20, pady=0)

    Shipping_Cost_Label = customtkinter.CTkLabel(main_add_frame, text="Spese di Spedizione", font=("Roboto Medium", -16))
    Shipping_Cost_Label.grid(row=10, column=0, padx=20, pady=(15, 5), sticky="n")

    Shipping_Cost_Entry = customtkinter.CTkEntry(main_add_frame, width=160, height=45, border_width=2, corner_radius=10)
    Shipping_Cost_Entry.grid(row=11, column=0, padx=20, pady=0)

    # Funzione di validazione e inserimento
    def check_input():
        card_id = Card_id_Entry.get().strip()
        card_name = Card_Name_Entry.get().strip()
        expansion_name = Expansion_ComboBox.get().strip()
        buy_value = Buy_Value_Entry.get().strip()
        actual_value = Actual_Value_Entry.get().strip()
        shipping_cost = Shipping_Cost_Entry.get().strip()

        if not card_id:
            tkinter.messagebox.showerror("Errore di inserimento", "Inserisci l'ID della carta.")
            return
        elif not card_name:
            tkinter.messagebox.showerror("Errore di inserimento", "Inserisci il nome della carta.")
            return
        elif not expansion_name:
            tkinter.messagebox.showerror("Errore di inserimento", "Seleziona l'espansione della carta.")
            return
        
        try:
            buy_value = float(buy_value) if buy_value else 0.0
            actual_value = float(actual_value) if actual_value else 0.0
            shipping_cost = float(shipping_cost) if shipping_cost else 0.0
        except ValueError:
            tkinter.messagebox.showerror("Errore", "I valori numerici non sono validi.")
            return

        # Inserisci la nuova carta nel database
        utils.insert_card(card_id, card_name, expansion_name, buy_value, actual_value, shipping_cost)

        # Aggiorna la ComboBox con le espansioni aggiornate
        new_expansions = utils.fetch_expansions()
        Expansion_ComboBox.configure(values=new_expansions)

        # Ricarica la tabella principale (Treeview)
        reload_table(self)

        add_item_menu.destroy()
        tkinter.messagebox.showinfo("Carta aggiunta", "La carta è stata aggiunta con successo!")

    # Bottone finale
    button1 = customtkinter.CTkButton(master=main_add_frame,
                                      text="Aggiungi Carta",
                                      width=200,
                                      height=50,
                                      border_width=2,
                                      border_color="#3484F0",
                                      fg_color="#343638",
                                      corner_radius=20,
                                      command=check_input)
    button1.grid(row=12, column=0, sticky="nwe", padx=20, pady=(20, 10))

"""---------- Funzione di filtro per espansione. -----------"""
def filter_by_expansion(self, choice):
    """Filtra la tabella per espansione (Card_Set)."""
    if choice == "All":
        reload_table(self)
    else:
        rows = utils.fetch_cards()
        self.table.delete(*self.table.get_children())
        filtered_rows = []
        for row in rows:
            if row[2] == choice:  # row[2] è Card_Set
                self.table.insert(parent='', index='end', text='',
                                  values=(row[1], row[2], row[3], row[4], row[5], row[6]))
                filtered_rows.append(row)
        simple_resize_treeview_columns(self.table, filtered_rows, char_width=9, padding=30)

"""---------- Finestra per modificare una carta selezionata. -----------"""
def edit_card_page(self):
    """Finestra per modificare una carta selezionata."""
    selected = self.table.selection()
    if not selected:
        tkinter.messagebox.showerror("Selezionare una carta")
        return

    rowid = selected[0]
    values = self.table.item(selected, 'values')

    edit_item_menu = customtkinter.CTkToplevel(self)
    edit_item_menu.title("Edit Item Menu")
    edit_item_menu.after(200, lambda: edit_item_menu.iconbitmap('Images/edit.ico'))
    #edit_item_menu.geometry(f"{global_height}x{global_width}")
    center_window(edit_item_menu)
    edit_item_menu.resizable(False, False)
    edit_item_menu.grid_columnconfigure(0, weight=1)
    edit_item_menu.grid_rowconfigure(0, weight=1)

    # Make the inner frame slightly narrower than the toplevel so contents don't overflow
    main_edit_frame = customtkinter.CTkFrame(master=edit_item_menu, corner_radius=10, height=240, width=320)
    main_edit_frame.grid(row=0, column=0, sticky="nswe", padx=15, pady=15)
    
    main_edit_frame.grid_columnconfigure(0, weight=1)
    for i in range(10):  # 10 righe, una per ogni widget
        main_edit_frame.grid_rowconfigure(i, weight=0)

    edit_item_menu.grab_set()

    # Nome carta
    Card_Name_Lablel = customtkinter.CTkLabel(master=main_edit_frame, text="Nome Carta", 
                                          font=("Roboto Medium", -16))
    Card_Name_Lablel.grid(row=0, column=0, sticky="nswe", padx=20, pady=(40, 5))

    Card_Name_Entry = customtkinter.CTkEntry(master=main_edit_frame,
                                    placeholder_text="",
                                    width=160,
                                    height=45,
                                    border_width=2,
                                    corner_radius=10)
    Card_Name_Entry.grid(row=1, column=0, sticky="nswe", padx=20, pady=0)
    Card_Name_Entry.insert(0, values[2])  # Nome

    # Espansione
    Expansion_Lablel = customtkinter.CTkLabel(master=main_edit_frame, text="Espansione", 
                                          font=("Roboto Medium", -16))
    Expansion_Lablel.grid(row=2, column=0, sticky="nswe", padx=20, pady=(15, 5))

    expansion_values = utils.fetch_expansions()
    expansion_combobox = customtkinter.CTkComboBox(master=main_edit_frame,
                                                   values=expansion_values,
                                                   button_color="#565b5e",
                                                   fg_color="#343638",
                                                   button_hover_color="#3484F0",
                                                   corner_radius=10)
    expansion_combobox.grid(row=3, column=0, sticky="nswe", padx=20, pady=(0, 5))
    expansion_combobox.set(values[3])  # Card_Set

    # Valore Acquisto
    Buy_Value_Lablel = customtkinter.CTkLabel(master=main_edit_frame, text="Valore di Acquisto",
                                          font=("Roboto Medium", -16))
    Buy_Value_Lablel.grid(row=4, column=0, sticky="nswe", padx=20, pady=(15, 5))

    Buy_Value_Entry = customtkinter.CTkEntry(master=main_edit_frame,
                                    placeholder_text='',
                                    width=160,
                                    height=45,
                                    border_width=2,
                                    corner_radius=10)
    Buy_Value_Entry.grid(row=5, column=0, sticky="nswe", padx=20, pady=0)
    Buy_Value_Entry.insert(0, values[4])  # Valore_acquisto

    # Valore Attuale
    Actual_Value_Lablel = customtkinter.CTkLabel(master=main_edit_frame, text="Valore Attuale",
                                          font=("Roboto Medium", -16))
    Actual_Value_Lablel.grid(row=6, column=0, sticky="nswe", padx=20, pady=(15, 5))

    Actual_Value_Entry = customtkinter.CTkEntry(master=main_edit_frame,
                                    placeholder_text='',
                                    width=160,
                                    height=45,
                                    border_width=2,
                                    corner_radius=10)
    Actual_Value_Entry.grid(row=7, column=0, sticky="nswe", padx=20, pady=0)
    Actual_Value_Entry.insert(0, values[5])  # Valore_Attuale

    # Spedizione
    Shipping_Lablel = customtkinter.CTkLabel(master=main_edit_frame, text="Spese di Spedizione",
                                          font=("Roboto Medium", -16))
    Shipping_Lablel.grid(row=8, column=0, sticky="nswe", padx=20, pady=(15, 5))

    Shipping_Entry = customtkinter.CTkEntry(master=main_edit_frame,
                                    placeholder_text='',
                                    width=160,
                                    height=45,
                                    border_width=2,
                                    corner_radius=10)
    Shipping_Entry.grid(row=9, column=0, sticky="nwe", padx=20, pady=0)
    Shipping_Entry.insert(0, values[6])  # Spedizione

    def check_input():
        card_name = Card_Name_Entry.get().strip()
        expansion_name = expansion_combobox.get().strip()
        buy_value = Buy_Value_Entry.get().strip()
        actual_value = Actual_Value_Entry.get().strip()
        shipping_cost = Shipping_Entry.get().strip()

        if not card_name or not expansion_name:
            tkinter.messagebox.showerror("Errore", "Riempire i campi obbligatori.")
            return

        try:
            buy_value = float(buy_value) if buy_value else 0.0
            actual_value = float(actual_value) if actual_value else 0.0
            shipping_cost = float(shipping_cost) if shipping_cost else 0.0
        except ValueError:
            tkinter.messagebox.showerror("Errore", "I valori numerici non sono validi.")
            return

        utils.update_card(rowid, card_name, expansion_name, buy_value, actual_value, shipping_cost)
        reload_table(self)
        edit_item_menu.destroy()
        tkinter.messagebox.showinfo("Item edited Successfully",
                                    "Your item has been edited successfully.")

    button1 = customtkinter.CTkButton(master=main_edit_frame,
                                      text="Salva Modifiche",
                                      width=200,
                                      height=50,
                                      border_width=2,
                                      border_color="#3484F0",
                                      fg_color="#343638",
                                      corner_radius=20,
                                      command=check_input)
    button1.grid(row=10, column=0, sticky="nwe", padx=20, pady=(20, 10))

"""---------- Funzione per centrare una finestra. -----------"""
def center_window(window):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - window.winfo_reqwidth()) // 2
    y = (screen_height - window.winfo_reqheight()) // 2
    window.geometry(f"+{x}+{y}")

"""---------- Pagina principale di vendita. -----------"""
def Sell_Page(self):
    charsize = 12
    style = ttk.Style()

    style.theme_use("default")

    style.configure("Treeview",
                    font=('Roboto', charsize),
                    background="#2a2d2e",
                    foreground="white",
                    rowheight=25,
                    fieldbackground="#343638",
                    bordercolor="#343638",
                    borderwidth=0)
    style.map('Treeview', background=[('selected', '#22559b')])

    style.configure("Treeview.Heading",
                    font = ('Roboto Medium', charsize, 'bold'),
                    background="#565b5e",
                    foreground="white",
                    relief="flat")
    style.map("Treeview.Heading",
                background=[('active', '#3484F0')])
    
    self.grid_columnconfigure(1, weight=1)
    self.grid_rowconfigure(0, weight=1)

    self.frame_left = customtkinter.CTkFrame(master=self,
                                                width=200,
                                                corner_radius=0)
    self.frame_left.grid(row=0, column=0, sticky="nswe")

    self.frame_right = customtkinter.CTkFrame(master=self)
    self.frame_right.grid(row=0, column=1, sticky="nswe", padx=15, pady=15)

    # ============ frame_left ============

    self.frame_left.grid_rowconfigure(0, minsize=10)
    self.frame_left.grid_rowconfigure(8, minsize=20)
    self.frame_left.grid_rowconfigure(11, minsize=10)

    self.menu_display = customtkinter.CTkFrame(master=self.frame_right,
                                                        corner_radius=15,
                                                        height=400,
                                                        width=600)
    self.menu_display.grid(row = 0, column = 0,pady=15, padx=15, sticky="nws")

    columns = ('Numero_Carta', 'Nome', 'Card_Set', 'Valore_acquisto', 'Valore_Attuale', 'Spedizione')

    self.table = ttk.Treeview(master=self.menu_display,
                                columns=columns,
                                height=17,
                                selectmode='browse',
                                show='headings')
    
    self.frame = customtkinter.CTkFrame(master=self.menu_display,
                                        corner_radius=15,
                                        height=400,
                                        width=600)
    
    self.frame.grid(row = 0, column = 1,pady=15, padx=15)
                                        

    self.table.column("#1", anchor="c", minwidth=50, width=50)
    self.table.column("#2", anchor="c", minwidth=120, width=120)
    self.table.column("#3", anchor="c", minwidth=120, width=220)
    self.table.column("#4", anchor="c", minwidth=220, width=120)
    self.table.column("#5", anchor="c", minwidth=100, width=100)
    self.table.column("#6", anchor="c", minwidth=100, width=100)
    self.table.column("#7", anchor="c", minwidth=100, width=100)

    #self.table.heading('ID', text='ID')
    self.table.heading('Numero_Carta', text='Numero Carta')
    self.table.heading('Nome', text='Nome')
    self.table.heading('Card_Set', text='Nome Set')
    self.table.heading('Valore_acquisto', text='Valore di Acquisto')
    self.table.heading('Valore_Attuale', text='Valore Attuale')
    self.table.heading('Spedizione', text='Spedizione')

    self.table.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)

    self.table.bind('<Motion>', 'break')

    self.label_1 = customtkinter.CTkLabel(master=self.frame_left,
                                            text="Menu",
                                            font=("Roboto Medium", -16))
    self.label_1.grid(row=1, column=0, pady=20, padx=10)

    self.button_1 = customtkinter.CTkButton(master=self.frame_left,
                                            text="Aggiungi Carta",
                                            corner_radius=15,
                                            border_width=1.5,
                                            border_color="#3484F0",  # alternative green: #33f05f
                                            fg_color="#343638",
                                            command = lambda: Add_card_page(self))
    self.button_1.grid(row=2, column=0, pady=(15, 15), padx=20)

    self.button_2 = customtkinter.CTkButton(master=self.frame_left,
                                            text="Delete Item",
                                            corner_radius=15,
                                            border_width=1.5,
                                            border_color="#3484F0",  # alternative red: #f03933
                                            fg_color="#343638",
                                            command=lambda: delete_button(self))
    self.button_2.grid(row=3, column=0, pady=15, padx=20)

    self.button_3 = customtkinter.CTkButton(master=self.frame_left,
                                            text="Edit Item",
                                            corner_radius=15,
                                            border_width=1.5,
                                            border_color="#3484F0",
                                            fg_color="#343638",
                                            command=lambda: edit_card_page(self))
    self.button_3.grid(row=4, column=0, pady=15, padx=20)

    self.optionmenu_1_values = ["All"] + utils.fetch_expansions()

    self.om_variable = tkinter.StringVar(self)
    self.om_variable.set(self.optionmenu_1_values[0])
    self.om_variable.trace('w', option_select(self))

    self.optionmenu_1 = customtkinter.CTkOptionMenu(master=self.frame_left, values=self.optionmenu_1_values,
                                                    corner_radius=15,
                                                    button_color="#565b5e",
                                                    fg_color="#343638",
                                                    button_hover_color="#3484F0",
                                                    command=lambda choice: filter_by_expansion(self, choice))
    self.optionmenu_1.grid(row=5, column=0, pady=(15, 140), padx=20)
    self.optionmenu_1.set("Sort by type")

    self.label_creator = customtkinter.CTkLabel(master=self.frame_left, text="Project created by:")
    self.label_creator.grid(row=10, column=0, pady=0, padx=20, sticky="w")

    self.label_creatorname = customtkinter.CTkLabel(master=self.frame_left, text="Melchiori Gianmarco",
                                                    font=("Roboto Medium", -16),
                                                    text_color="#c1c1c1")
    self.label_creatorname.grid(row=11, column=0, pady=(0, 10), padx=20, sticky="w")

    # ============ frame_right ============

    self.frame_right.rowconfigure((0, 1, 2, 3), weight=1)
    self.frame_right.rowconfigure(7, weight=10)
    self.frame_right.columnconfigure((0, 1), weight=1)
    self.frame_right.columnconfigure(2, weight=0)

    def selection_remove(selection):
        self.table.selection_remove(self.table.focus())
        print("Deselected item")

    self.table.bind("<Escape>", selection_remove)

    reload_table(self)

def option_select(self, *args):
    return self.om_variable.get()

def delete_button(self):
    selected = self.table.selection()
    if selected:
        rowid = selected[0]
        utils.delete_card(rowid)
        reload_table(self)
    else:
        tkinter.messagebox.showerror("No item selected error",
                                        "You have to select an item to delete from the database before deleting")