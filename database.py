import sqlite3 as sql

with sql.connect("baza.db") as con:
    cur = con.cursor()
    
    cur.execute("""CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        age INTEGER
        )""")
    
    cur.execute("""CREATE TABLE IF NOT EXISTS xaridlar(
        id INTEGER PRIMARY KEY,
        user_id INTEGER,
        product_name TEXT,
        price INTEGER
        )""")
    
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(1, 'Maqsadbek', 'Qurbonboyev', 15)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(1, 1, 'Pirashka', 44000)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(2, 'Bobur', 'Jovliyev', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(2, 2, 'Somsa', 34000)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(3, 'Husniddin', 'Urinboyev', 15)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(3, 3, 'Pepsi', 24000)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(4, 'Maqsadbek', 'Qoziyev', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(4, 4, 'Marojniy', 50000)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(5, 'Ganijon', 'Norimov', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(5, 5, 'Pitsa', 94000)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(6, 'Sobirov', 'Ozodbek', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(6, 6, 'Xot-dog', 35000)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(7, 'Amirxon', 'Komuljonov', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(7, 7, 'Coca-cola', 24000)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(8, 'Ibrohimjon', 'Qalandarov', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(8, 8, 'Pirashka', 24000)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(9, 'Mominjon', 'Rustamov', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(9, 9, 'Xot-dog', 25000)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(10, 'Marjona', 'Setmamatova', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(10, 10, 'Pirashka', 25000)""")

    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(11, 'Maftuna', 'Ramatova', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(11, 11, 'Pirashka', 23000)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(12, 'Zuhra', 'Jumanazarov', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(12, 12, 'Pirashka', 21000)""")
    
    cur.execute("""INSERT OR IGNORE INTO users(id, first_name, last_name, age)
                VALUES(13, 'Ruxshona', 'Jorabekova', 16)""")
    
    cur.execute("""INSERT OR IGNORE INTO xaridlar(id, user_id, product_name, price)
                VALUES(13, 13, 'Pirashka', 24000)""")

    #con.commit()
    
    ## MA'LUMOTLARNI CHIQARISH
    
    # print("=== Foydalanuvchilar ===")
    # cur.execute("SELECT * FROM users")
    # for row in cur.fetchall():
    #     print(row)
        
    # print("\n=== Xaridlar ===")
    # cur.execute("SELECT * FROM xaridlar")
    # for row in cur.fetchall():
    #     print(row)
        
    # print("\n=== Foydalanuvchilar va xaridlar(JOIN) ===")
    # cur.execute("""
    #     SELECT u.first_name, u.last_name, x.product_name, x.price
    #     FROM users u
    #     LEFT JOIN xaridlar x ON u.id = x.user_id        
    # """)
    # for row in cur.fetchall():
    #     print(row)
        
    # DELETE - MA'LUMOTLARNI O'CHIRISH
    
    # 1) Bitta qatorni o'chirish(WHERE bilan)
    # id=2 bo'lgan foydalanuvchini o'chiramiz
    # cur.execute("DELETE FROM users WHERE first_name = 'Xusniddin'")
    # con.commit()
    
    # print("\n=== id=2 o'chirilgandan keyin users jadvali ===")
    # cur.execute("SELECT * FROM users")
    # for row in cur.fetchall():
    #     print(row)
        
    # 2) Shart bo'yicha o'chirish
    # Narxi 20000 dan past bo'lgan xaridlarni o'chiramiz
    # cur.execute("DELETE FROM xaridlar WHERE price < 20000")
    # con.commit()
    
    # print("\n===Narxi 20000 dan past xaridlar o'chirildi ===")
    # cur.execute("SELECT * FROM xaridlar")
    # for row in cur.fetchall():
    #     print(row)
        
    # 3) jadvaldagi barcha ma'lumotlarni o'chirish (jadval o'zi qoladi)
    # cur.execute("DELETE * FROM xaridlar")
    # con.commit()
    
    # print("\n=== xaridlar jadvali tozalandi(jadval bor ,lekin bo'sh) ===")
    # cur.execute("SELECT * FROM xaridlar")
    # print(cur.fetchall()) # [] - bo'sh ro'yxat
    
    # DROP TABLE -JADVALNI BUTUNLAY YO'Q QILISH
    
    # DROP TABLE jadvalni o'zi bilan birga barcha ma' lunotlarni yo'q qiladi
    # IF EXISTS - agar jadval mavjud bo'lmasa xatolik bermaydi
    # cur.execute("DROP TABLE IF EXISTS xaridlar")
    # con.commit()
    
    # print("\n=== xaridlar jadvali butunlay o'chirildi(DROP TABLE) ===")
    
    #     Endi xaridlar jadvalidan SELECT qilsak xatolik beradi:
    # try:
    #     cur.execute("SELECT * FROM xaridlar")
    # except sq.OperationalError as e:
    #     print(f"xatolik : {e}") # "no  such table:xaridlar"
        
    # users jadvalini ham o'chiramiz
    # cur.execute("DROP TABLE IF EXISTS users")
    # con.commit()
    # print("users jadvali ham o'chirildi")