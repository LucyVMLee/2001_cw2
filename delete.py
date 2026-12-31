from config import db, ma, conn
from flask import abort, make_response, render_template, redirect, request
import requests;
import json;
from trial import return_userID, get_user_deets


def deleteUser(user):
    returntype = ""
    print("HERE")
    if request.mimetype == "application/x-www-form-urlencoded":
        newName = request.form.to_dict()
        returntype = "html"
    elif isinstance(newName):
        newName = json.loads(newName)
        returntype = "yaml"
    if(returntype=="html"):
        userID = return_userID()
        cursor = conn.cursor()
        cursor.execute("SELECT ListID FROM [CW2].[SavedListOfTrails] WHERE UserID=?", (userID))
        trail_list = cursor.fetchall()
        for i in range(0, len(trail_list)):
            trailid = trail_list[i][0]
            cursor.execute("EXEC [CW2].[deleteSavedList] @listID=?, @userid=?" (trailid, userID))
            conn.commit()
        cursor.execute("EXEC [CW2].[delete_user_without list] @userid=?", (userID))
        message = "Your account has been deleted"
        return make_response(render_template("user_to_login_page.html", message = message ))
