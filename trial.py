from config import db, ma, conn
from flask import abort, make_response

def get_all():
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM [dbo].[CW1.UserDetails]")
    data = cursor.fetchall()
    print(data)
    return make_response(f"DATA: {data}", 200)
