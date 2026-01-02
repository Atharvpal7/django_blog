import sqlite3
conn=sqlite3.connect('db.sqlite3')
cur=conn.cursor()
try:
    cur.execute("SELECT app, name FROM django_migrations ORDER BY id")
    rows=cur.fetchall()
    if not rows:
        print('(no migrations applied)')
    for r in rows:
        print(r[0], r[1])
except Exception as e:
    print('ERROR:', e)
finally:
    conn.close()
