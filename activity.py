from config import db, ma, conn
from flask import abort, make_response, render_template, redirect, request
import requests;
import json;
from trial import return_userID, get_user_deets
from authenticator import send_to_authenticator

def get_past_activity_choices_swagger(credentials):
    credentials = request.get_json()
    response = send_to_authenticator(credentials)
    if '200' in response.status:
        email = credentials['email']
        password = credentials['password']
        get_user_deets(email, password)
        userID = return_userID()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM [CW2].[user_activities] WHERE UserID=?", (userID))
        activities = cursor.fetchall()
        returnarray = []
        for i in range(0, len(activities)):
            activityName = "Activity " + str(i)
            activity = activities[i][1]
            addinfo = {
                activityName: activity
            }
            returnarray.append(addinfo)
        print(f"array {returnarray}")
        return make_response(returnarray, 200)
    else:
        message = "credentials not valid"
        make_response(message, 200)


def get_past_activity_choices():
    cursor = conn.cursor()
    userID = return_userID()
    cursor.execute("SELECT * FROM [CW2].[user_activities] WHERE UserID=?", (userID))
    user_info = cursor.fetchall()
    
    print(f"userinfo: {user_info}")
    if user_info:
        send_info = []
        backpack = ""
        bike_tour = ""
        birding = ""
        camping = ""
        cc_skii = ""
        fish = ""
        hike = ""
        horseback = ""
        moutain_bike = ""
        off_road = ""
        paddle = ""
        road_bike = "" 
        rock = ""
        run = ""
        scenic_drive = ""
        skii = ""
        snowshoe = ""
        walk = ""
        for i in range(0, len(user_info)):
            print(i)
            
            if user_info[i][1] == 'Backpacking':
                backpack = ' Backpacking'
            elif user_info[i][1] == 'Bike touring':
                bike_tour = ' Bike touring'
            elif user_info[i][1] == "Birding":
                birding = ' Birding'
            elif user_info[i][1] == "Camping":
                camping = ' Camping'
            elif user_info[i][1] == "Cross-country skiing":
                cc_skii = ' Cross-country skiing'
            elif user_info[i][1] == "Fishing":
                fish = ' Fishing'
            elif user_info[i][1] == "Hiking":
                hike = ' Hiking'
            elif user_info[i][1] == "Horseback riding":
                horseback = ' Horseback riding'
            elif user_info[i][1] == "Mountain biking":
                moutain_bike = ' Mountain biking'
            elif user_info[i][1] == "Off-road driving":
                off_road = ' Off-road driving'
            elif user_info[i][1] == "Paddle sports":
                paddle = ' Paddle sports'
            elif user_info[i][1] == "Road biking":
                road_bike = ' Road biking'
            elif user_info[i][1] == "Rock climbing":
                rock = ' Rock climbing'
            elif user_info[i][1] == "Scenic driving":
                scenic_drive = ' Scenic driving'     
            elif user_info[i][1] == "Running":
                run = ' Running'
            elif user_info[i][1] == "Skiing":
                skii = ' Skiing'
            elif user_info[i][1] == "Snowshoeing":
                snowshoe = ' Snowshoeing'
            elif user_info[i][1] == "Walking ":
                walk = ' Walking '          
    if backpack=="" and bike_tour=="" and birding=="" and camping=="" and cc_skii=="" and fish==""and hike==""and horseback==""and moutain_bike==""and off_road==""and paddle==""and road_bike==""and rock==""and run==""and scenic_drive==""and skii==""and snowshoe=="" and walk=="":
        start = "You have not previously stated your favourite activities, please click as many of the boxes below as you want, and then press save changes"
        ending = ""
        return make_response(render_template("activity.html", start=start, ending = ending))
    else:
        start = f"You have previously selected the following options: "
        first = False
        if(backpack!=""):
            if first == True:
                start = start + ","
            else:
                first = True 
            start = start + backpack
        if(bike_tour!=""):
            if first == True:
                start = start + "," 
            else:
                first = True    
            start = start + bike_tour
        if(birding!=""):
            if first == True:
                start = start + "," 
            else:
                first = True    
            start = start + birding
        if(camping!=""):
            if first == True:
                start = start + "," 
            else:
                first = True    
            start = start + camping
        if(cc_skii!=""):
            if first == True:
                start = start + "," 
            else:
                first = True    
            start = start + cc_skii
        if(fish!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + fish
        if(hike!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + hike
        if(horseback!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + horseback
        if(moutain_bike!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + moutain_bike
        if(off_road!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + off_road
        if(paddle!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + paddle
        if(road_bike!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + road_bike
        if(rock!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + rock
        if(run!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + run
        if(scenic_drive!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + scenic_drive
        if(skii!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + skii
        if(snowshoe!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + snowshoe
        if(walk!=""):
            if first == True:
                start = start + "," 
            else:
                first = True   
            start = start + walk
        ending = "If you wish to change these options, select new preferences below. If you want to add other options onto your existing preferences, please select your existing ones below"
        print("INFOOOO")
        print(send_info)
        return make_response(render_template("activity.html", start=start, ending = ending))


    
def update_activity_choices(updated_info):
    returntype = ""
    print("HERE")
    if request.mimetype == "application/x-www-form-urlencoded":
        updated_info = request.form.to_dict()
        returntype = "html"
    else:
        updated_info = request.get_json()
        returntype = "yaml"    
    if(returntype=="html"):
        print(f"infoooo: {updated_info}" )
        userID = return_userID()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM [CW2].[UserChosenActivities] WHERE UserID=?", [userID])
        originalids = cursor.fetchall()
        print(f"originalid {originalids}")
        print(updated_info)
        print("KEYS:", list(updated_info.keys()))
        print("BACKPACKING FOUND:", "Birding" in updated_info)
        newIDs = []
        if ('Backpacking' in updated_info):
            newIDs.append(1)
        if('Bike' in updated_info):
            newIDs.append(2)
        if('Birding' in updated_info):
            newIDs.append(3)
        if('Camping' in updated_info):
            newIDs.append(4)
        if('cc_skii' in updated_info):
            newIDs.append(5)
        if('Fishing' in updated_info):
            newIDs.append(6)
        if('Hiking' in updated_info):
            newIDs.append(7)
        if('Horseback' in updated_info):
            newIDs.append(8)
        if('Mountain' in updated_info):
            newIDs.append(9)
        if('Off-road' in updated_info):
            newIDs.append(10)
        if('Paddle' in updated_info):
            newIDs.append(11)
        if('Road_biking' in updated_info):
            newIDs.append(12)
        if('Rock_climbing' in updated_info):
            newIDs.append(13)
        if('Running' in updated_info):
            newIDs.append(14)
        if('Scenic_driving' in updated_info):
            newIDs.append(15)
        if('Skiing' in updated_info):
            newIDs.append(16)
        if('Snowshoeing' in updated_info):
            newIDs.append(17)
        if('Walking' in updated_info):
            newIDs.append(19)
        
        if len(newIDs) == 0:
            print("nope")
        else:
            print(newIDs)
            for i in range(0, len(originalids)):
                currentID = originalids[i][1]
                print(f"id {currentID}")
                if currentID not in  newIDs:
                    userID = int(userID)
                    currentID = int(currentID)
                    cursor.execute("DELETE FROM [CW2].[UserChosenActivities] WHERE UserID=? AND ActivityID=? ", (userID, currentID))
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
                cursor.execute("INSERT INTO [CW2].[UserChosenActivities] VALUES (?,?)", [userID, currentID ])
                conn.commit()

            cursor.execute("SELECT * FROM [CW2].[UserChosenActivities] WHERE UserID=?", [userID])
            print(cursor.fetchall())
            return make_response(render_template("success_message.html"))
            
        #need to get the ids out of the originalids array thingy
        

    else:
        response = send_to_authenticator(updated_info)
        if '200' in response.status:
            email = updated_info['email']
            password = updated_info['password']
            name = updated_info['ActivityName']
            get_user_deets(email, password)
            userID = return_userID()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM [CW2].[ActivityChoices] WHERE ActivityName=?", (name))
            check = cursor.fetchall()
            print(check)
            if check:
                id = check[0][0]
                cursor.execute("INSERT INTO [CW2].[UserChosenActivities] (UserID, ActivityID) VALUES (?,?)", (userID, id))
                conn.commit()
                message = "Activity choice updated"
                return make_response(message, 200)
            else:
                message = "Invalid activity name, please try again"
                return make_response(message, 200)
        else:
            message = "invalid credentials"
            return make_response(message, 200)

