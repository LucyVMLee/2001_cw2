from config import db, ma, conn
from flask import abort, make_response, render_template, redirect
import requests;
from trial import get_user_deets

def send_to_authenticator(info):
    print(info)
    response = requests.post('https://web.socem.plymouth.ac.uk/COMP2001/auth/api/users', json = info)
    print(f"STATUS: {response.status_code}")
    if response.status_code == 200:
        if "False" in response.text:
            print("wah wahhhh")
            print(response.text)
            
            
            return redirect("/errorr_logging_in/", 303)
        else:
            print(f"response text: {response.text[1]}")
            print(info['email'])
            useremail = info['email']
            password = info['password']
            if get_user_deets(useremail, password) == None:
                print("wah wahh")
                return redirect("/error_logging_in/, 303")
            else:
                print(response.json())
                return redirect("/user_home_page/", 303)
    else: 
        print("wah wahhhh")
        print(response.text)
        return redirect("/errorr_logging_in/", 303)



