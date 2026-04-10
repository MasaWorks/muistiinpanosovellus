import sqlite3
from datetime import datetime
conn = sqlite3.connect("muistiinpanot.db")
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS kayttaja (
    KayttajaID INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    salasana TEXT NOT NULL
)
               """)


cursor.execute("""CREATE TABLE IF NOT EXISTS muistiinpano (
    MuistiinpanoID INTEGER PRIMARY KEY AUTOINCREMENT,
    KayttajaID INTEGER NOT NULL,
    Nimi TEXT NOT NULL,
    Pvm TEXT NOT NULL, 

    FOREIGN KEY (KayttajaID) REFERENCES Kayttaja(KayttajaID)
)
               """)

def lisaa_muistiinpano(kayttaja_id, nimi):
    pvm = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO muistiinpano (KayttajaID, Nimi, Pvm) VALUES (?, ?, ?)",
        (kayttaja_id, nimi, pvm)
    )
    conn.commit()

def hae_kaikki(kayttaja_id):
    cursor.execute(
        "SELECT * FROM muistiinpano WHERE KayttajaID = ?",
        (kayttaja_id,)
    )
    return cursor.fetchall()

def hae_edellinen(kayttaja_id):
    cursor.execute(
        """
        SELECT * FROM muistiinpano
        WHERE KayttajaID = ?
        ORDER BY Pvm DESC
        LIMIT 1
        """,
        (kayttaja_id,)
    )
    return cursor.fetchone()

def login():
    username = input("Käyttäjänimi: ")
    salasana = input("Salasana: ")

    cursor.execute(
        "SELECT KayttajaID FROM kayttaja WHERE username = ? AND salasana = ?",
        (username, salasana)
    )

    result = cursor.fetchone()
    
    if result:
        print("Kirjautuminen onnistui!")
        return result[0]
    else:
        print("Kirjautuminen epäonnistui.")
        return None
    
def register():
    username = input("Anna käyttäjänimi: ")
    salasana = input("Lisää salasana: ")

    cursor.execute(
        "INSERT INTO kayttaja (username, salasana) VALUES (?, ?)",
        (username, salasana)
    )
    conn.commit()

    print("Käyttäjä luotu!")
    
while True:
    user_id = None
    while user_id is None:
        print("\n1. Kirjaudu")
        print("2. Rekisteröidy")
        print("3. Lopeta")

        valinta = input("Valinta: ")
        if valinta == "1":
            user_id = login()

        elif valinta == "2":
            register()
        elif valinta == "3":
            print("Sammutetaan...")
            conn.close()
            exit()
    while True:
        print("\n1. Näytä edellinen muistiinpano")
        print("2. Lisää muistiinpano")
        print("3. Näytä kaikki muistiinpanot")
        print("4. Lopeta")


        valinta = input("Valinta: ")

        if valinta == "1":
            print(hae_edellinen(user_id))

        elif valinta == "2":
            nimi = input("Kirjoita muistiinpano: ")
            lisaa_muistiinpano(user_id, nimi)
            print("Muistiinpano lisätty!")
        elif valinta == "3":
            print(hae_kaikki(user_id))
        elif valinta == "4":
            break
        else:
            print("Virheellinen valinta")

