from config import db, ma, conn
from flask import abort, make_response, render_template, redirect, request
import requests;
import json;
from trial import return_userID

def get_user_choices():
    cursor = conn.cursor()
    userID = return_userID()
    cursor.execute("SELECT * FROM [CW2].[get_all_user_email_choices] WHERE UserID=?", (userID))
    user_info = cursor.fetchall()
    
    print(f"userinfo: {user_info}")
    if user_info:
        send_info = []
        gear = ""
        offers = ""
        discount = ""
        tips = ""
        announcements = ""
        none = ""
        for i in range(0, len(user_info)):
            print(i)
            send_info.append((user_info[i])[2])
            if user_info[i][2] == 'From gear shop':
                gear = ' emails from the gear shop'
            elif user_info[i][2] == 'Exclusive offers':
                offers = ' emails about exclusive offers'
            elif user_info[i][2] == "Discounts":
                discount = ' emails about discounts'
            elif user_info[i][2] == "Product tips":
                tips = ' emails about product tips'
            elif user_info[i][2] == "New feature announcements":
                announcements = ' emails about new features'
            elif user_info[i][2] == "None":
                none = ' I do not want to recieve any additional emails'
    if gear=="" and offers=="" and discount=="" and tips=="" and announcements=="" and none=="":
        start = "You have not previously stated your email preferences, please click as many of the boxes below as you want, and then press save changes"
        ending = ""
        return make_response(render_template("email_choices.html", start=start, ending = ending))
    else:
        start = f"You have previously selected the following options: "
        first = False
        if(gear!=""):
            if first == True:
                start = start + ","
            else:
                first = True 
            start = start + gear
        if(offers!=""):
            if first == True:
                start = start + "," 
            else:
                first = True    
            start = start + offers
        if(discount!=""):
            if first == True:
                start = start + "," 
            else:
                first = True    
            start = start + discount
        if(tips!=""):
            if first == True:
                start = start + "," 
            else:
                first = True    
            start = start + tips
        if(announcements!=""):
            if first == True:
                start = start + "," 
            else:
                first = True    
            start = start + announcements
        if(none!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + none
        ending = "If you wish to change these options, select new preferences below. If you want to add other options onto your existing preferences, please select your existing ones below"
        print("INFOOOO")
        print(send_info)
        return make_response(render_template("email_choices.html", start=start, ending = ending))


    
def update_choices(updated_info):
    returntype = ""
    print("HERE")
    if request.mimetype == "application/x-www-form-urlencoded":
        updated_info = request.form.to_dict()
        returntype = "html"
    elif isinstance(updated_info, bytes):
        updated_info = json.loads(updated_info)
        returntype = "yaml"
    if(returntype=="html"):
        error = ""
        print(f"infoooo: {updated_info}" )
        userID = return_userID()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM [CW2].[get_all_user_email_choices] WHERE UserID=?", [userID])
        originalids = cursor.fetchall()
        print(f"originalid {originalids}")
        print(updated_info)
        newIDs = []
        if ('gearshop' in updated_info):
            newIDs.append(1)
        if('exclusive' in updated_info):
            newIDs.append(2)
        if('discounts' in updated_info):
            newIDs.append(3)
        if('tips' in updated_info):
            newIDs.append(4)
        if('newFeature' in updated_info):
            newIDs.append(5)
        if('none' in updated_info):
            newIDs.append(6)
            if(len(newIDs)!=1):
                print("cant have no emails and another option")
                error = "Error! You cannot select 'no emails' and another email choice, please try again"
        if len(newIDs) == 0:
            print("nope")
            error = "Error! You haven't selected an email preference, please select at least one and then save again"
            return make_response(render_template("email_preferences_error.html", error=error))
        else:
            if error != "":
                return make_response(render_template("email_preferences_error.html", error=error))
            else:
                print(newIDs)
                for i in range(0, len(originalids)):
                    currentID = originalids[i][1]
                    print(f"id {currentID}")
                    if currentID not in  newIDs:
                        userID = int(userID)
                        currentID = int(currentID)
                        cursor.execute("DELETE FROM [CW2].[UserChosenEmailPreferences] WHERE UserID=? AND PreferenceID=? ", (userID, currentID))
                        conn.commit()
                    else:
                        add = []
                        for i in range(0, len(newIDs)):
                            print(f"current {currentID}   newid {newIDs}")
                            if(newIDs[i]!=currentID):
                                add.append(newIDs[i])
                        newIDs = add
                for i in range(0, len(newIDs)):
                    currentID = newIDs[i]
                    cursor.execute("INSERT INTO [CW2].[UserChosenEmailPreferences] VALUES (?,?)", [userID, currentID ])
                    conn.commit()

                cursor.execute("SELECT * FROM [CW2].[UserChosenEmailPreferences] WHERE UserID=?", [userID])
                print(cursor.fetchall())
                return make_response(render_template("success_message.html"))
            
        #need to get the ids out of the originalids array thingy
        



