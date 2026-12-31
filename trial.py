from config import db, ma, conn
from flask import abort, make_response
import requests;

userID = ""



def get_all():
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM [dbo].[CW1.UserDetails]")
    data = cursor.fetchall()
    print(data)
    return make_response(f"DATA: {data}", 200)

def get_user_deets(email, password):
    global userID
    cursor = conn.cursor()
    cursor.execute("SELECT User_ID FROM [CW2].[Login_Details] WHERE email=? AND password=?", (email, password))
    data = cursor.fetchall()
    print(data)
    userID = data[0][0]
    print(f"userID: {userID}")
    if data[0] is None:
        return None
    else: 
        return True
def set_to_null():
    userID=""
def return_userID():
    return userID