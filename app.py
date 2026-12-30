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


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
