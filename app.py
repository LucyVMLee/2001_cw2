from flask import render_template
import connexion

app = connexion.App(__name__, specification_dir="./")
app.add_api("swagger.yml")


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/errorr_logging_in/")
def home_error():
    return render_template("home_with_error_message.html")

@app.route("/user_home_page/")
def user_home_page():
    return render_template("user_choose_options.html")

@app.route("/account_info/")
def user_account_info():
    return render_template("account_details.html")

@app.route("/user_email_choices/")
def user_email_choices():
    return render_template("email_choices.html")

@app.route("/make_new_list/")
def make_new_list():
    return render_template("make_new_list.html")

@app.route("/back_to_lists/")
def go_back_to_saved_list_home():
    return render_template("saved_list.html")

@app.route("/deleted/")
def home_after_delete():
    return render_template("home.html")
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
