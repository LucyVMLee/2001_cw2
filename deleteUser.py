from config import db, ma, conn
from flask import abort, make_response, render_template, redirect, request
import requests;
import json;
from trial import return_userID, get_user_deets
from authenticator import send_to_authenticator
def deleteUserForSwagger(username=None):
    print ("AHHHH")
    user_info =  request.get_json()
    print("USER TYPE: ", type(user_info))
    print("CONTENT TYPE:", request.content_type)
    print("IS JSON:", request.is_json)
    response = send_to_authenticator(user_info)
    if response== "success":
        print("yippee")
    print(f"respo {response.status}")
    if('200' in response.status):
        cursor = conn.cursor()
        email = user_info['email']
        password = user_info['password']
        get_user_deets(email, password)
        userID = return_userID()  
        print(f"userid {userID}")   
        userID= int(userID)
        cursor.execute("SELECT ListID FROM [CW2].[SavedListOfTrails] WHERE UserID=?", (userID))
        trail_list = cursor.fetchall()
        for i in range(0, len(trail_list)):
            trailid = trail_list[i][0]
            cursor.execute("EXEC [CW2].[deleteSavedList] @listID=?, @userid=?", (trailid, userID))
            conn.commit()
        cursor.execute("EXEC [CW2].[delete_user_without list] @userid=?", (userID))
        conn.commit()
        message = "your account information has been successfully deleted"
        return make_response(message, 200)   
    else:
        message = "login credentials not valid"
        return make_response(message, 404)