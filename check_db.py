# import sqlite3

# conn = sqlite3.connect("seqvision.db")
# cursor = conn.cursor()

# cursor.execute("SELECT * FROM reconstructions")

# rows = cursor.fetchall()

# for row in rows:
#     print(row)

# conn.close()

from database import init_db, get_all_videos

# CREATE TABLE FIRST
init_db()

videos = get_all_videos()

print("Stored Videos:\n")

for v in videos:
    print(v)