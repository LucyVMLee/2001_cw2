from config import db, ma, conn
from flask import abort, make_response, render_template, redirect, request
import requests;
import json;
from trial import return_userID, get_user_deets, set_to_null

def user_signout():
    set_to_null()
    print("yeahh")
    message = "You have signed out successfully"
    return make_response(render_template("user_to_login_page.html", message = message ))