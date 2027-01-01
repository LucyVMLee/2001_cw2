from config import db, ma, conn
from flask import abort, make_response, render_template, request, redirect
import requests;
import json;
from trial import return_userID, get_user_deets
from authenticator import send_to_authenticator

def get_account_information(info=None):
    print("YEA")
    returntype = ""
    if request.is_json:
        info = request.get_json()
        returntype = "yaml"
    else:
        returntype = "html"
    if(returntype=="html"):
        fName = ""
        lName = ""
        DOB = ""
        Address = ""
        AboutMe = ""
        Height = ""
        Weight = ""
        PhoneNum = ""
        email = ""
        cursor = conn.cursor()
        userID = return_userID()
        print(f"uid: {userID}")
        cursor.execute("SELECT * FROM [dbo].[CW1.get_user_login_profile_data] WHERE UserID=?", (userID))
        user_info = cursor.fetchone()
        print(f"userinfo: {user_info}")
        arrayOfSections = ['Null', 'AboutMe', 'DOB',  'fName', 'Height', 'lName', 'PhoneNum', 'Weight', 'email']
        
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
                print("fname")
            elif arrayOfSections[i] == 'lName':
                lName = add_info
                print("lname")
            elif arrayOfSections[i] == 'DOB':
                DOB = add_info
                print("dob")
            elif arrayOfSections[i] == "Address":
                Address = add_info
                print("add")
            elif arrayOfSections[i] == 'AboutMe':
                AboutMe = add_info
                print("abtme")
            elif arrayOfSections[i] == "Height":
                Height = add_info
                ("height")
            elif arrayOfSections[i] == "Weight":
                Weight = add_info
                print("weight")
            elif arrayOfSections[i] == "PhoneNum":
                PhoneNum = add_info
                print("phnoe")
            elif arrayOfSections[i] == "email":
                email = add_info
                print("email")
            
        return make_response(render_template("account_details.html", fName=fName, lName=lName, DOB=DOB, Address=Address, AboutMe=AboutMe, Height=Height, Weight=Weight, PhoneNum=PhoneNum, email=email))
    else:
        response = send_to_authenticator(info)
        if '200' in response.status:
            email = info["email"]
            password = info["password"]
            if get_user_deets(email, password) == True:
                cursor = conn.cursor()
                userID = return_userID()
                cursor.execute("SELECT * FROM [dbo].[CW1.get_user_login_profile_data] WHERE UserID=?", (userID))
                user_info = str(cursor.fetchone())
                return make_response(user_info, 200)
            else:
                abort(404, "no user information found")
        else:
            message = "invalid credentials"
            return make_response(message, 404)


def update_account_information_html(updated_info):
    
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
    return make_response(render_template("success_message.html"))

def update_account_information(updated_info):
    updated_info = request.get_json()
    response = send_to_authenticator(info)
    if '200' in response.status:
        email = updated_info["email"]
        password = updated_info["password"]
        if get_user_deets(email, password) == True:
            cursor = conn.cursor()
            aboutme = updated_info["AboutMe"]
            userID = return_userID()
            cursor.execute("UPDATE [dbo].[CW1.UserDetails] SET AboutMe=? WHERE UserID=?", (aboutme, userID))
            conn.commit()
            return make_response("about me information successfully updated", 200)
        else:
            abort(404, "no user information found")
    else:
        message = "invalid credentials"
        return make_response(message, 200)




