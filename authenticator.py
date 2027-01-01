from config import db, ma, conn
from flask import abort, make_response, render_template, request, redirect
import json;
import requests;
from trial import get_user_deets

def send_to_authenticator(info):
    print(info)
    returntype = ""
    if request.mimetype == "application/x-www-form-urlencoded":
        info = request.form.to_dict()
        returntype = "html"
    elif isinstance(info, bytes):
        info = json.loads(info)
        returntype = "yaml"
    response = requests.post('https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users', json = info)
    print(f"STATUS: {response.status_code}")
    if response.status_code == 200:
        if "False" in response.text:
            useremail = info['email']
            password = info['password']
            print(f"email {useremail}   passsword {password}")
            if(useremail=="test" and password=="test"):
                if get_user_deets("test", "test") == None:
                    print("wah wahh")
                    if returntype=="html":
                        return redirect("/error_logging_in/, 303")
                    else:
                        abort(404, "login credentials incorrect")
                else:
                    print("yaya")
                    print(response.json())
                    if(returntype=="html"):
                        return redirect("/user_home_page/", 303)
                    else:
                        return make_response("user successfully logged in", 200)
            else:
                print("wah wahhhh")
                print(response.text)
                
                if(returntype=="html"):   
                    return redirect("/errorr_logging_in/", 303)
                else:
                    abort(404, "login credentials incorrect")                
        else:
            print(f"response text: {response.text[1]}")
            print(info['email'])
            useremail = info['email']
            password = info['password']
            if get_user_deets(useremail, password) == None:
                print("wah wahh")
                if returntype=="html":
                    return redirect("/error_logging_in/, 303")
                else:
                    abort(404, "login credentials incorrect")
            else:
                print(response.json())
                if(returntype=="html"):
                    return redirect("/user_home_page/", 303)
                else:
                    return make_response("user successfully logged in", 200)
    else: 
        print("wah wahhhh")
        print(response.text)
        email = info['email']
        password = info['password']
        print(f"eamil {email}")
        print(f"pword : {password}")
        if (returntype=="html"):
            return redirect("/errorr_logging_in/", 303)
        else:
            abort(404, "error connecting to api")



