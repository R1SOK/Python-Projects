import sqlite3

db = sqlite3.connect('newdb.db')
# create cursor
c = db.cursor()
#название описание 
# c.execute("""CREATE TABLE articles (
#         title text,
#         full_text text,
#         views integer,
#         author text
# ) """)
#c.execute("INSERT INTO articles VALUES ('GOIDA ZOV','wegsfvsvsv', 1149, 'Ohloxustin')")

c.execute("SELECT title FROM articles")
print(c.fetchall())
c.execute("SELECT * FROM articles")
print(c.fetchall())
c.execute("SELECT views FROM articles")
print(c.fetchone())
c.execute("SELECT rowid FROM articles")

print(c.fetchmany(1)) 

db.commit()
db.close()