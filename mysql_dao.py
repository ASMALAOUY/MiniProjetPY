import mysql.connector
from produit import Produit
from client import Client

class MySQLDAO:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="boutique"
        )
        self.create_tables()

    def create_tables(self):
        cur = self.conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS produits (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255),
                prix DOUBLE
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS clients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nom VARCHAR(255),
                email VARCHAR(255) UNIQUE
            )
        """)

    # ---------- PRODUIT ----------
    def ajouter_produit(self, nom, prix):
        cur = self.conn.cursor()
        cur.execute("INSERT INTO produits (nom, prix) VALUES (%s, %s)", (nom, prix))
        self.conn.commit()

    def lister_produits(self):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM produits")
        return [Produit(*row) for row in cur.fetchall()]

    def modifier_prix(self, id_prod, nouveau_prix):
        cur = self.conn.cursor()
        cur.execute("UPDATE produits SET prix=%s WHERE id=%s", (nouveau_prix, id_prod))
        self.conn.commit()

    # ---------- CLIENT ----------
    def ajouter_client(self, nom, email):
        cur = self.conn.cursor()
        cur.execute("INSERT INTO clients (nom, email) VALUES (%s, %s)", (nom, email))
        self.conn.commit()

    def lister_clients(self):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM clients")
        return [Client(*row) for row in cur.fetchall()]

    def rechercher_client_email(self, email):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM clients WHERE email=%s", (email,))
        row = cur.fetchone()
        return Client(*row) if row else None
