from sqlite3 import *
import os

# Determina il path della cartella genitore di questo file
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, 'Data')
os.makedirs(data_dir, exist_ok=True)
path = os.path.join(data_dir, 'DB.db')
def create_database():
    conn = connect(path)
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS Carta
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,Card_id TEXT,Nome Varchar NOT NULL, Card_Set Varchar NOT NULL, Valore_acquisto DOUBLE, Valore_Attuale DOUBLE, Spedizione DOUBLE)""")
    conn.commit()
    conn.close()

def insert_card(Card_id, nome, Card_Set, Valore_acquisto, Valore_Attuale, Spedizione):
    conn = connect(path)
    c = conn.cursor()
    c.execute("INSERT INTO Carta (Card_id, Nome, Card_Set, Valore_acquisto, Valore_Attuale, Spedizione) VALUES (?, ?, ?, ?, ?, ?)",
              (Card_id, nome, Card_Set, Valore_acquisto, Valore_Attuale, Spedizione))
    conn.commit()
    conn.close()

def fetch_cards():
    conn = connect(path)
    c = conn.cursor()
    c.execute("SELECT * FROM Carta")
    cards = c.fetchall()
    conn.close()
    return cards

def fetch_expansions():
    conn = connect(path)
    c = conn.cursor()
    c.execute("SELECT DISTINCT Card_Set FROM Carta")
    expansions = c.fetchall()
    conn.close()
    return [expansion[0] for expansion in expansions]

def update_card(Card_id, nome, Card_Set, Valore_acquisto, Valore_Attuale, Spedizione):
    conn = connect(path)
    c = conn.cursor()
    c.execute("UPDATE Carta SET Nome=?, Card_Set=?, Valore_acquisto=?, Valore_Attuale=?, Spedizione=? WHERE Card_id=?",
              (nome, Card_Set, Valore_acquisto, Valore_Attuale, Spedizione, Card_id))
    conn.commit()
    conn.close()

def delete_card(id):
    print ("Deleting card with id:", id)
    conn = connect(path)
    c = conn.cursor()
    c.execute("DELETE FROM Carta WHERE id=?", (id,))
    conn.commit()
    conn.close()   
