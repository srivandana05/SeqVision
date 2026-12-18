# import sqlite3

# def init_db():

#     conn = sqlite3.connect("seqvision.db")
#     cursor = conn.cursor()

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS reconstructions(
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         video_hash TEXT UNIQUE,
#         output_path TEXT
#     )
#     """)

#     conn.commit()
#     conn.close()


# def check_video_exists(video_hash):

#     conn = sqlite3.connect("seqvision.db")
#     cursor = conn.cursor()

#     cursor.execute(
#         "SELECT output_path FROM reconstructions WHERE video_hash=?",
#         (video_hash,)
#     )

#     result = cursor.fetchone()

#     conn.close()

#     return result


# def save_video(video_hash, output_path):

#     conn = sqlite3.connect("seqvision.db")
#     cursor = conn.cursor()

#     cursor.execute(
#         "INSERT INTO reconstructions(video_hash,output_path) VALUES(?,?)",
#         (video_hash, output_path)
#     )

#     conn.commit()
#     conn.close()



import sqlite3

DB_NAME = "seqvision.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reconstructions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        video_hash TEXT UNIQUE,
        session_id TEXT,
        output_path TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

def check_video_exists(video_hash):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT session_id, output_path 
    FROM reconstructions
    WHERE video_hash=?
    """, (video_hash,))

    result = cursor.fetchone()
    conn.close()

    return result

def save_video(video_hash, session_id, output_path):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO reconstructions(video_hash, session_id, output_path)
    VALUES (?, ?, ?)
    """, (video_hash, session_id, output_path))

    conn.commit()
    conn.close()

def get_all_videos():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT session_id, output_path, created_at
    FROM reconstructions
    ORDER BY created_at DESC
    """)

    videos = cursor.fetchall()
    conn.close()

    return videos

def delete_video(session_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT output_path FROM reconstructions WHERE session_id=?
    """, (session_id,))

    result = cursor.fetchone()

    if result:
        output_path = result[0]

        cursor.execute("""
        DELETE FROM reconstructions WHERE session_id=?
        """, (session_id,))

        conn.commit()
        conn.close()

        return output_path

    conn.close()
    return None


def get_video_by_session(session_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT session_id, output_path, created_at
    FROM reconstructions
    WHERE session_id=?
    """, (session_id,))

    video = cursor.fetchone()
    conn.close()

    return video