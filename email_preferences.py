from config import db, ma, conn
from flask import abort, make_response, render_template, redirect
import requests;
from trial import return_userID

def get_user_choices():
    cursor = conn.cursor()
    userID = return_userID()
    cursor.execute("SELECT * FROM [CW2].[get_all_user_email_choices] WHERE UserID=?", (userID))
    user_info = cursor.fetchall()
    print(f"userinfo: {user_info}")
    if user_info:
        send_info = []
        for i in range(0, len(user_info)):
            print(i)
            send_info.append((user_info[i])[2])
        print("INFOOOO")
        print(send_info)
        return True

    
def update_account_information(updated_info):
    userID = return_userID()
    cursor = conn.cursor()
    fName = updated_info['fName']
    lName = updated_info['lName']
    DOB = updated_info['DOB']
    address = updated_info['address']
    AboutMe = updated_info['aboutMe']
    height = updated_info['height']
    weight = updated_info['weight']
    phonenum = updated_info['phonenum']
    cursor.execute("UPDATE [dbo].[CW1.UserDetails] SET FirstName=?, LastName=?, DateOfBirth=?, Address=?, AboutMe=?, Height=?, Weight=?, [Phone number]=? WHERE UserID=?",(fName, lName, DOB, address, AboutMe, height, weight, phonenum, userID))
    print("updated")
    conn.commit()



