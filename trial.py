from config import db, ma, conn
from flask import abort, make_response, request
import requests;

userID = ""



def get_all(credentials):
    returntype = ""
    if request.mimetype == "application/x-www-form-urlencoded":
        credentials = request.form.to_dict()
        returntype = "html"
    else:
        credentials = request.get_json()
        returntype = "yaml"    
    if returntype == "html":
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM [CW2].[UserInformation]")
        data = cursor.fetchall()
        print(data)
        return make_response(f"DATA: {data}", 200)
    else:
        cursor = conn.cursor()
        email = credentials['email']
        password = credentials['password']
        cursor.execute("SELECT User_ID FROM [CW2].[Login_Details] WHERE email=? AND password=?", (email, password))
        userID = cursor.fetchone()[0]
        cursor.execute("SELECT * FROM [CW2].[UserInformation] WHERE UserID=?", (userID))
        information = cursor.fetchone()
        returnarray = []
        addinfo = {
            "id": information[0],
            "first name": information[1],
            "last name": information[2],
            "Date of birth": information[3],
            "Address": information[4],
            "About me": information[5],
            "Height": information[6],
            "Weight": information[7],
            "Phone number": information[8]

        }
        returnarray.append(addinfo)
        return make_response(returnarray, 200)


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