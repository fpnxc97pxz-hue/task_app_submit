import sqlite3
from datetime import datetime

conn = sqlite3.connect("tasks.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    created_at TEXT,
    done INTEGER DEFAULT 0
)
""")
conn.commit()

def add_task():
    title = input("タスク名: ")
    cur.execute(
        "INSERT INTO tasks (title, created_at) VALUES (?, ?)",
        (title, datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    conn.commit()
    print("追加しました")

def show_tasks():
    rows = cur.execute("SELECT id, title, created_at, done FROM tasks").fetchall()
    print("\nID | タイトル | 作成日 | 状態")
    print("-" * 40)
    for r in rows:
        status = "完了" if r[3] else "未完了"
        print(f"{r[0]} | {r[1]} | {r[2]} | {status}")

def complete_task():
    tid = input("完了にするID: ")
    cur.execute("UPDATE tasks SET done = 1 WHERE id = ?", (tid,))
    conn.commit()
    print("完了にしました")

def delete_task():
    tid = input("削除するID: ")
    cur.execute("DELETE FROM tasks WHERE id = ?", (tid,))
    conn.commit()
    print("削除しました")

while True:
    print("\n1:追加 2:一覧 3:完了 4:削除 0:終了")
    choice = input("選択: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "0":
        break
    else:
        print("無効な入力")

conn.close()