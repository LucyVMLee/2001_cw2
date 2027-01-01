from config import db, ma, conn
from flask import abort, make_response, render_template, redirect, request
import requests;
import json;
from trial import return_userID, get_user_deets
from authenticator import send_to_authenticator
def getall_html():
    cursor = conn.cursor()
    userID = return_userID()
    list1 = ""
    list2 = ""
    list3 = ""
    list4 = ""
    error = ""
    cursor.execute("SELECT * FROM [CW2].[get_user_trail_lists] WHERE UserID=?", (userID))
    user_info = cursor.fetchall()
    print("user_info")
    print(user_info)
    for i in range(0, len(user_info)):
        if i==0:
            list1 = user_info[i][2]
        elif i==1:
            list2 = user_info[i][2]
        elif i==2:
            list3 = user_info[i][2]
        elif i==3:
            list4 = user_info[i][2]
        else:
            error = "You do not have any saved lists yet, please create one"
    return make_response(render_template("saved_list.html", list1=list1, list2=list2, list3=list3, list4=list4, error=error ))
    

def getall(info):
    useremail = info['email']
    password = info['password']
    get_user_deets(useremail, password)
    userID = return_userID()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM [CW2].[get_user_trail_lists] WHERE UserID=?", (userID))
    user_info = cursor.fetchall()
    returnarray = []
    for i in range(0, len(user_info)):
        name = user_info[i][2]
        addinfo = {
            "Trail name": name
        }
        returnarray.append(addinfo)
    return make_response(returnarray, 200)
    


def getlist(listinfo):
    returntype = ""
    if request.mimetype == "application/x-www-form-urlencoded":
        listinfo = request.form.to_dict()
        returntype = "html"
    else:
        listinfo = request.get_json()
        returntype = "yaml"
    if(returntype=="html"):
        userID = return_userID()
        print(listinfo)
        pointer = ""
        if('1' in listinfo):
            print("YEEEHAW")
            pointer = 0
        elif('2' in listinfo):
            pointer = 1
        elif('3' in listinfo):
            pointer = 2
        elif('4' in listinfo):
            pointer = 3
        cursor = conn.cursor()
        print(f"POINTERRR {pointer}")
        cursor.execute("SELECT * FROM [CW2].[get_user_trail_lists] WHERE UserID=?", [userID])
        listofLists = cursor.fetchall()
        listName = listofLists[pointer][2]
        print(f"list of lists {listofLists[pointer]}")
        listID = listofLists[pointer][1]
        cursor.execute("SELECT * FROM [CW2].[get_trails_in_list] WHERE ListID=? AND UserID=?", (listID, userID))
        listofTrails = cursor.fetchall()
        print(f"List of trails {listofTrails}")
        if listofTrails:
            trail1 = ""
            trail2 = ""
            trail3 = ""
            trail4 = ""
            for i in range(0, len(listofTrails)):
                if i == 0:
                    trail1 = listofTrails[i][2] + ", " + listofTrails[i][3]
                elif i == 1:
                    trail2 = listofTrails[i][2] + ", " + listofTrails[i][3]
                elif i == 2:
                    trail3 = listofTrails[i][2] + ", " + listofTrails[i][3]
                elif i == 3:
                    trail4 = listofTrails[i][2] + ", " + listofTrails[i][3]
            return make_response(render_template("view_list.html", listID=listID, listName=listName, trail1 = trail1, trail2 = trail2, trail3= trail3, trail4 = trail4))
        else:
            return make_response(render_template("view_list_error.html", listID=listID))
    else:
        response = send_to_authenticator(listinfo)
        if '200' in response.status:
            email = listinfo['email']
            password = listinfo['password']
            id = listinfo['listID']
            get_user_deets(email, password)
            userID = return_userID()
            cursor = conn.cursor()
            returnarray = []
            cursor.execute("SELECT * FROM [CW2].[SavedListOfTrails] WHERE UserID=? AND ListID=?", [userID, id])
            listofLists = cursor.fetchall()
            listName = listofLists[0][0]
            jsonlist = {
                "Name": listName
            }
            returnarray.append(jsonlist)
            print(f"list of lists {id}")
            listID = id
            cursor.execute("SELECT * FROM [CW2].[get_trails_in_list] WHERE ListID=? AND UserID=?", (listID, userID))
            listofTrails = cursor.fetchall()
            print(listofTrails)
            for i in range(0, len(listofTrails)):
                trail = listofTrails[i][2]
                trail_location = listofTrails[i][3]
                name = "Trail" + str(i+1) + "_Name"
                location = "Trail"+str(i+1)+ "_Location"
                addinfo = {
                    name: trail,
                    location: trail_location
                }
                returnarray.append(addinfo)
            return make_response(returnarray, 200)
        else:
            message = "credentials invalid"
            return make_response(message, 404)       
        
def deletelist_html(listid):
    print(listid)  
    userID = return_userID()
    array = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
    for i in range(0, 10):
        if array[i] in listid:
            listID = array[i]
            cursor = conn.cursor()
            cursor.execute("EXEC [CW2].[deleteSavedList] @listID=?, @userid=?", (listID, userID))     
            conn.commit()
            message = "You have successfully deleted your saved list of trails"
            return make_response(render_template("list_success_message.html", message=message))
def deletelist_swagger(namelist=None):
    namelist =  request.get_json()
    response = send_to_authenticator(namelist)
    print(f"respo {response}")
    if('200' in response.status):
        print("yippee")
        print(f"respo {response.status}")
        
        cursor = conn.cursor()
        email = namelist['email']
        password = namelist['password']
        get_user_deets(email, password)
        userID = return_userID()  
        print(f"userid {userID}")   
        userID= int(userID)
        listname = namelist['listName']
        cursor.execute("SELECT * FROM [CW2].[SavedListOfTrails] WHERE UserID=? AND ListName=?", (userID, listname))
        listid = cursor.fetchone()
        if listid:
            listid = listid[0]
            print(f"listid {listid}")
            cursor.execute("EXEC [CW2].[deleteSavedList] @listID=?, @userid=?", (listid, userID))
            conn.commit()
            message = "list deleted successfully"
            return make_response(message, 200)
        else:
            print("nuh uh")
            message = "no list with that name"
            return make_response(message, 203)
    else:
        message = "credentials not valid"
        return make_response(message, 404)
def create_new(newName):
    returntype = ""
    print("HERE")
    if request.mimetype == "application/x-www-form-urlencoded":
        newName = request.form.to_dict()
        returntype = "html"
    else:
        newName = request.get_json()
        returntype = "yaml"
    if(returntype=="html"):
        userID = return_userID()
        name = newName['name']
        cursor = conn.cursor()
        cursor.execute("EXEC [CW2].[addNewListName] @listName=?, @userid=?", (name, userID))
        conn.commit()
        message = f"New list created with the name {name}"
        return make_response(render_template("list_success_message.html", message=message))
    else:
        response = send_to_authenticator(newName)
        if '200' in response.status:
            email = newName['email']
            password = newName['password']
            name = newName['listName']
            get_user_deets(email, password)
            userID = return_userID()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO [CW2].[SavedListOfTrails] (ListName, UserID) VALUES (?,?)", (name, userID))
            conn.commit()
            message = "New list successfully made!"
            return make_response(message, 200)
        else:
            message = "credentials invalid"
            return make_response(message, 404)

