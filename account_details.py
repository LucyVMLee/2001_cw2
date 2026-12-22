from config import db, ma, conn
from flask import abort, make_response, render_template, redirect
import requests;
from trial import return_userID

def get_account_information():
    print("YEA")
    fName = ""
    lName = ""
    DOB = ""
    Address = ""
    AboutMe = ""
    Height = ""
    Weight = ""
    PhoneNum = ""
    cursor = conn.cursor()
    userID = return_userID()
    print(f"uid: {userID}")
    cursor.execute("SELECT * FROM [dbo].[CW1.UserDetails] WHERE UserID=?", (userID))
    user_info = cursor.fetchone()
    print(f"userinfo: {user_info}")
    arrayOfSections = ['Null', 'fName', 'lName', 'DOB', 'Address', 'AboutMe', 'Height', 'Weight', 'PhoneNum']
    
    for i in range(0, 9):
        print(len(user_info)-i)
        print(f"eyyeeeee: {i} and user info = {user_info[i]}")
        add_info = ""
        if user_info[i] == None:
            add_info = " "
        else:
            add_info = user_info[i]
        if arrayOfSections[i] == 'fName':
            fName = add_info
        elif arrayOfSections[i] == 'lName':
            lName = add_info
        elif arrayOfSections[i] == 'DOB':
            DOB = add_info
        elif arrayOfSections[i] == "Address":
            Address = add_info
        elif arrayOfSections[i] == 'AboutMe':
            AboutMe = add_info
        elif arrayOfSections[i] == "Height":
            Height = add_info
        elif arrayOfSections[i] == "Weight":
            Weight = add_info
        elif arrayOfSections[i] == "PhoneNum":
            PhoneNum = add_info
    
    return make_response(render_template("account_details.html", fName=fName, lName=lName, DOB=DOB, Address=Address, AboutMe=AboutMe, Height=Height, Weight=Weight, PhoneNum=PhoneNum))
    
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



