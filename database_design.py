import sqlite3

conn = sqlite3.connect("game_data.db")  
conn.execute("PRAGMA foreign_keys = ON;")

cursor = conn.cursor() 

def data_base_setup():
    """Database tables setup"""

    #PLAYER TABLE
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS PLAYER (
                   PlayerID INTEGER,
                   Username VARCHAR(16),
                   Gold INTEGER DEFAULT 0,
                   CONSTRAINT player_pk PRIMARY KEY (PlayerID)
                   )
                   """)
    
    #LEVELING TABLE
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS LEVELING (
                   PlayerID INTEGER,
                   Experience REAL,
                   Level INTEGER,
                   CONSTRAINT leveling_pk PRIMARY KEY (PlayerID),
                   CONSTRAINT leveling_fk FOREIGN KEY (PlayerID) REFERENCES PLAYER(PlayerID)
                   )
                   """)
    
    #WEAPONS TABLE
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS WEAPON_HAS (
                   PlayerID INTEGER DEFAULT 0,
                   Bow INTEGER DEFAULT 0,
                   Sword INTEGER DEFAULT 0,
                   Dagger INTEGER DEFAULT 0,
                   CONSTRAINT weapon_has_pk PRIMARY KEY (PlayerID),
                   CONSTRAINT weapons_has_fk FOREIGN key (PlayerID) REFERENCES PLAYER(PlayerID)
                   )
                   """)
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS WEAPON (
                   WeaponID INTEGER,
                   Description CHAR(100),
                   Damage INTEGER,
                   Effect TEXT,
                   CONSTRAINT weapon_pk PRIMARY KEY (WeaponID)
                   )
                   """)
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS ARMOR (
                   ArmorID INTEGER,
                   Description CHAR(100),
                   Absorb INTEGER,
                   Shielding INTEGER,
                   CONSTRAINT armor_pk PRIMARY KEY (ArmorID)
                   )
                   """)
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS ITEMS (
                   PlayerID INTEGER,
                   ItemID INTEGER,
                   Quantity INTEGER DEFAULT 0,
                   CONSTRAINT items_pk PRIMARY KEY (PlayerID, ItemID),
                   CONSTRAINT items_fk FOREIGN KEY (PlayerID) REFERENCES PLAYER(PlayerID),
                   CONSTRAINT items_fk2 FOREIGN KEY (ItemID) REFERENCES ITEMS_MASTER(ItemID)
                   )
                   """)
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS ENEMIES (
                   EnemyID INTEGER,
                   Name CHAR(15),
                   Dialogue TEXT,
                   Hp INTEGER,
                   Damage INTEGER,
                   Xp_reward REAL,
                   Location TEXT,
                   CONSTRAINT enemies_pk PRIMARY KEY (EnemyId)
                   )
                   """)
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS NPC (
                   Npc_ID INTEGER,
                   Name CHAR(15),
                   Dialogue TEXT,
                   Hp INTEGER,
                   Location TEXT,
                   CONSTRAINT npc_pk PRIMARY KEY (Npc_Id)
                   )
                   """)
    
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS ITEMS_MASTER (
                   ItemID INTEGER,
                   Name CHAR(15),
                   Description CHAR(100),
                   Effect TEXT,
                   CONSTRAINT items_master_pk PRIMARY KEY (ItemID)
                   )
                   """)
    conn.commit()

def add_new_player(player_id, username):
    """Adds a new player to the database"""
    try:
        cursor.execute("""
                       INSERT INTO PLAYER (PlayerID, Username, Gold)
                       VALUES(?, ?, ?)
                       """, (player_id, username, 30))
        
        cursor.execute("""
                       INSERT INTO WEAPON_HAS (PlayerID, Bow, Sword, Dagger)
                       Values(?, ?, ?, ?)
                       """, (player_id, 0, 0, 0))
        
        cursor.execute("""
                        INSERT INTO LEVELING (PlayerID, Experience, Level)
                       Values(?, ?, ?)
                       """, (player_id, 0.0, 1))
        conn.commit()

    except sqlite3.IntegrityError as e:
        print(f"Error creating player {e}")


conn.close()