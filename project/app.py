from cs50 import SQL
from flask import Flask, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash
# I used the code I made from CS50's challenge Finance as a template, that is why there are some similarities at the beginning
from helpers import login_required

# Configure application
app = Flask(__name__)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///project.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response

# This is the code of the index website
@app.route("/", methods=["GET", "POST"])
@login_required
def index():
    # First I will make sure the user no longer has access to an external user id.
    # This is only available for admins and required for viewing someone's history.
    session["external_user_id"] = None
    # Then the code will check if the user is using post or get
    if request.method == "POST":
        # If it is post, it means that the user is filtering the user's table to see it in different order or
        # searching for a specific user. In order to find a specific user, the program gathers all the data in the filter section
        username = request.form.get("username")
        name = request.form.get("name")
        lastName = request.form.get("lastName")
        id = request.form.get("ID")
        hours = request.form.get("hours")
        hourStatus = request.form.get("hourStatus")
        order = request.form.get("order")
        direction = request.form.get("direction")
        # With all the data gathered, the input variable will make a query for filtering the table, based on the user input
        input = "SELECT * FROM users"
        # It is important to check if the user inserted data
        if username or name or lastName or id or hours or (hourStatus and hourStatus != "No Filter"):
            input = input + " WHERE "
        if username:
            input = input + "username LIKE '%" + username + "%'"
            if name or lastName or id or hours or (hourStatus and hourStatus != "No Filter"):
                input = input + " AND "
        if name:
            input = input + "name LIKE '%" + name + "%'"
            if lastName or id or hours or (hourStatus and hourStatus != "No Filter"):
                input = input + " AND "
        if lastName:
            input = input + "lastName LIKE '%" + lastName + "%'"
            if id or hours or (hourStatus and hourStatus != "No Filter"):
                input = input + " AND "
        if id:
            input = input + "id = " + id
            if hours or (hourStatus and hourStatus != "No Filter"):
                input = input + " AND "
        if hours:
            input = input + "hours = " + hours
            if (hourStatus and hourStatus != "No Filter"):
                input = input + " AND "
        if hourStatus and hourStatus != "No Filter":
            input = input + "hourStatus = '" + hourStatus + "'"
        if order and not direction:
            input = input + " ORDER BY " + order
        elif not order and direction:
            input = input + " ORDER BY id " + direction
        elif order and direction:
            input = input + " ORDER BY " + order + " " + direction
        # Once the query is complete, the rows variable will store the table and send it to the index.html website.
        rows = db.execute(input)
        return render_template("index.html", table=rows)
    else:
        # If the user uses the Get method, it will only insert the table into the user's screen.
        rows = db.execute("SELECT * FROM users")
        return render_template("index.html", table=rows)
# This route turns a user into an admin or turns an admin into a normal user
@app.route("/makeAdmin", methods=["GET", "POST"])
@login_required
def makeAdmin():
    """Register Hour Request"""
    # First the program gets rid of the user's ability to check another's user information
    if session["admin"]:
        session["external_user_id"] = None
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # If the method is Post, then the user's information will be stored
        userID = request.form.get("adminUserID")
        data = db.execute("SELECT * FROM users WHERE id = ?", userID)
        admin = data[0]["admin"]
        if admin == 0 or admin == "0":
            # If the user isn't an admin, then the user will become an Admin
            db.execute("UPDATE users SET admin = 1 WHERE id == ?", userID)
            rows = db.execute("SELECT * FROM users")
            return render_template("index.html", table=rows, messages = "Admin Procedure Complete: User is now admin")
        else:
            # else the user will no longer be an admin
            db.execute("UPDATE users SET admin = 0 WHERE id == ?", userID)
            rows = db.execute("SELECT * FROM users")
            return render_template("index.html", table=rows, messages = "Admin Procedure Complete: User is no longer admin")
    else:
        # In case the user tried to use Get, nothing will happen.
        rows = db.execute("SELECT id, username, name, lastName, hourStatus, hours FROM users")
        return render_template("index.html", table=rows)

# This route allows users to send working hours requests to admins
@app.route("/registerHours", methods=["GET", "POST"])
@login_required
def registerHours():
    """Register Working Hours"""
    if session["admin"]:
        session["external_user_id"] = None
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # If the method is POST, it means that the user sent all the information for the request
        # First, the program recieves all the users information
        userID = session["user_id"]
        data = db.execute("SELECT * FROM users WHERE id = ?", userID)
        username = data[0]["username"]
        name = data[0]["name"]
        lastName = data[0]["lastName"]
        hours = request.form.get("hours")
        status = request.form.get("hourStatus")
        description = request.form.get("description")
        # Here the code ensures that the user sent all the data
        if not hours or not status or not description:
            return render_template("registerHours.html", messages = "Register Error: All data must be filled")
        # Then it checks that the hour status data is with valid information
        if status != 'More' and  status != 'Less':
            return render_template("registerHours.html", messages = "Register Error: Data was filled incorrectly")
        # The same happens with the hours
        try:
            hours = int(hours)
        except ValueError:
            # Handle the exception
            return render_template("registerHours.html", messages = "Register Error: The hours data was filled incorrectly. Only positive numbers are permitted")
        if  hours <= 0:
            return render_template("registerHours.html", messages = "Register Error: The hours data was filled incorrectly. Only positive numbers are permitted")
        # Once all data is confirmed to be correct, it is inserted into the hoursRequests table
        db.execute("INSERT INTO hoursRequests (userID, username, name, lastName, hours, status, description) VALUES(?,?, ?,?,?,?,?)", userID, username, name, lastName, hours, status, description)
        # Finally a message is displayed that the registration was submitted correctly
        return render_template("registerHours.html", messages ="Registration Complete: Wait until Admin validates the information sent")
    # This is the code that runs when the reques method is GET
    else:
        return render_template("registerHours.html")

# This is the code of the user's history website
@app.route("/history", methods=["GET", "POST"])
@login_required
def history():
    """Show history of work hours"""
    # The history function is a query that will return all the information needed for the history.html website.
    if request.method == "POST":
        # In the Post method there are 2 options, either the user is filtering data of a table or an admin is viewing someone's history
        # First the program checks for the filtering of the table
        historyID = request.form.get("historyID")
        userID = request.form.get("userID")
        hours = request.form.get("hours")
        status = request.form.get("status")
        acceptanceStatus = request.form.get("acceptanceStatus")
        order = request.form.get("order")
        direction = request.form.get("direction")
        # This if checks if the user is filtering his own table
        if not userID and session["external_user_id"] == None:
            input = "SELECT * FROM history WHERE userID = " + str(session["user_id"])
            data = db.execute("SELECT * FROM users WHERE id = ?", session["user_id"])
        # This if checks if the user is an admin and is checking someone's search history
        elif session["admin"] and userID:
            session["external_user_id"] = userID
            input = "SELECT * FROM history WHERE userID = " + str(session["external_user_id"])
            data = db.execute("SELECT * FROM users WHERE id = ?", session["external_user_id"])
        # This if checks if the user is filtering someone's search history
        elif session["external_user_id"]:
            input = "SELECT * FROM history WHERE userID = " + str(session["external_user_id"])
            data = db.execute("SELECT * FROM users WHERE id = ?", session["external_user_id"])
        # Then the table is filtered with a query.
        if historyID or acceptanceStatus or hours or (status and status != "No Filter"):
                input = input + " AND "
        if acceptanceStatus:
            input = input + "acceptanceStatus = '" + acceptanceStatus + "'"
            if historyID or hours or (status and status != "No Filter"):
                input = input + " AND "
        if historyID:
            input = input + "historyID = " + historyID
            if hours or (status and status != "No Filter"):
                input = input + " AND "
        if hours:
            input = input + "hours = " + hours
            if (status and status != "No Filter"):
                input = input + " AND "
        if status and status != "No Filter":
            input = input + "status = '" + status + "'"
        if order and not direction:
            input = input + " ORDER BY " + order
        elif not order and direction:
            input = input + " ORDER BY requestID " + direction
        elif order and direction:
            input = input + " ORDER BY " + order + " " + direction
        # Once the query is complete, the rows variable stores the information and sends it to the history.html
        rows = db.execute(input)
        # This information is used to let the user know who's history is viewing
        username = data[0]["username"]
        fullName = data[0]["name"] + " " + data[0]["lastName"]
        return render_template("history.html", table=rows, username = username, fullName = fullName)
    else:
        if session["admin"] == None:
            session["external_user_id"] = None
        # If the method is get, the user's history table is displayed in the website.
        rows = db.execute("SELECT * FROM history WHERE userID = ?", session["user_id"])
        data = db.execute("SELECT * FROM users WHERE id = ?", session["user_id"])
        # This information is used to let the user know who's history is viewing
        username = data[0]["username"]
        fullName = data[0]["name"] + " " + data[0]["lastName"]
        return render_template("history.html", table=rows, username = username, fullName = fullName)

# I used Cs50's login funcion from Finance, but adjusted it to define if the user is an admin or not
@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""
    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":

        # Ensure username was submitted
        if not request.form.get("username"):
            return render_template("login.html", messages = "Log in error: User must provide username")
        # Ensure password was submitted
        elif not request.form.get("password"):
             return render_template("login.html", messages = "Log in error: User must provide password")

        # Query database for username
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], request.form.get("password")):
            return render_template("login.html", messages = "Log in error: There is an invalid username and/or password")
        session["user_id"] = rows[0]["id"]
        # If the user is admin, then the user will have some special abilities
        if rows[0]["admin"] != 0:
            session["admin"] = True
        else:
            session["admin"] = False
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))
        session["username"] = request.form.get("username")
        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")

# I used Cs50's logout funcion from Finance
@app.route("/logout")
def logout():
    """Log user out"""
    session["external_user_id"] = None
    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")

# Here is the code for page where an admin can admit new users into the hours bank.
@app.route("/adminUsers", methods=["GET", "POST"])
@login_required
def adminUsers():
    # First the website confirms that the user is an admin
    if session["admin"]:
        session["external_user_id"] = None
        if request.method == "POST":
            # If the method is POST, the program will filter the table. It will start by gathering all the user's information
            username = request.form.get("username")
            name = request.form.get("name")
            lastName = request.form.get("lastName")
            id = request.form.get("ID")
            order = request.form.get("order")
            direction = request.form.get("direction")
            # Then the query will be made based on the information of the user.
            input = "SELECT id, username, name, lastName FROM newUsers"
            if username or name or lastName or id:
                input = input + " WHERE "
            if username:
                input = input + "username LIKE '%" + username + "%'"
                if name or lastName or id:
                    input = input + " AND "
            if name:
                input = input + "name LIKE '%" + name + "%'"
                if lastName or id:
                    input = input + " AND "
            if lastName:
                input = input + "lastName LIKE '%" + lastName + "%'"
                if id:
                    input = input + " AND "
            if id:
                input = input + "id = " + id
            if order and not direction:
                input = input + " ORDER BY " + order
            elif not order and direction:
                input = input + " ORDER BY id " + direction
            elif order and direction:
                input = input + " ORDER BY " + order + " " + direction
            # Once the query is complete, the rows variable will store the filtered table.
            rows = db.execute(input)
            return render_template("adminUsers.html", table=rows)
        else:
            rows = db.execute("SELECT id, username, name, lastName FROM newUsers")
            return render_template("adminUsers.html", table=rows)


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # This variables store the information of the user
        username = request.form.get("username")
        name = request.form.get("name")
        lastName = request.form.get("lastName")
        password = request.form.get("password")
        # This checks are important for a more secure password
        check1 = False
        check2 = False
        # Ensure username, password, and the password validation was submitted
        if not username or not password or not name or not lastName or not request.form.get("confirmation"):
            return render_template("register.html", messages = "Register Error: All data must be filled")
        # Here it is ensuring that both passwords are the same
        elif password != request.form.get("confirmation"):
            return render_template("register.html", messages = "Register Error: The two passwords inserted are not the same")
        # Here the password is verified to have a letter and a number
        for character in password:
            if character.isdigit():
                check1 = True
            elif character.isalpha():
                check2 = True
        if check1 == False or check2 == False:
            # return render_template("register.html", message = 3)
            return render_template("register.html", messages = "Register Error: The password must at least have 1 letter and 1 number")
        # This will verify if the username exists
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))
        # If the  username doesn't exist, then it will be obtained by the new user
        if len(rows) != 1:
            db.execute("INSERT INTO newUsers (username, hash, name, lastName) VALUES(?, ?, ?, ?)", username, generate_password_hash(password), name, lastName)
            return render_template("login.html", messages ="Registration Complete: Wait until Admin validates account to log in")
        else:
            # Here the user is told that the username exists
            return render_template("register.html", messages = "Register Error: The Username already exists")
    # This is the code that runs when the reques method is GET
    else:
        return render_template("register.html")

@app.route("/registerNewUsers", methods=["GET", "POST"])
@login_required
def registerNewUsers():
    """Register New User"""
    if session["admin"]:
        session["external_user_id"] = None
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # This variables store the information of the user
        id = request.form.get("registerUserID")
        data = db.execute("SELECT * FROM newUsers WHERE id = ?", id)
        username = data[0]["username"]
        name = data[0]["name"]
        lastName = data[0]["lastName"]
        password = data[0]["hash"]
        # This checks are important for a more secure password
        # Ensure username, password, and the password validation was submitted
        if not username or not password or not name or not lastName:
            rows = db.execute("SELECT id, username, name, lastName FROM newUsers")
            return render_template("adminUsers.html", table=rows, messages = "Register Error: The user didn't registered all data. Ask user to register again and delete account")
        # This will verify if the username exists
        rows = db.execute("SELECT * FROM users WHERE username = ?", username)
        # If the  username doesn't exist, then it will be obtained by the new user
        if len(rows) < 1:
            db.execute("INSERT INTO users (username, hash, name, lastName) VALUES(?, ?, ?, ?)", username, password, name, lastName)
            db.execute("DELETE FROM  newUsers WHERE id = ?", id)
            rows = db.execute("SELECT id, username, name, lastName FROM newUsers")
            return render_template("adminUsers.html", table=rows, messages ="Registration Complete: The new user got the ability to log in.")
        else:
            # Here the user is told that the username exists
            rows = db.execute("SELECT id, username, name, lastName FROM newUsers")
            return render_template("adminUsers.html", table=rows, messages = "Register Error: The Username already exists. Delete the account and tell user to register again.")

@app.route("/registerHourRequest", methods=["GET", "POST"])
@login_required
def registerHourRequest():
    """Register Hour Request"""
    if session["admin"]:
        session["external_user_id"] = None
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # This variables store the information of the user
        requestID = request.form.get("acceptRequestID")
        data = db.execute("SELECT * FROM hoursRequests WHERE requestID = ?", requestID)
        userID = data[0]["userID"]
        username = data[0]["username"]
        name = data[0]["name"]
        lastName = data[0]["lastName"]
        hours = data[0]["hours"]
        status = data[0]["status"]
        description = data[0]["description"]
        acceptanceStatus = "Accepted"
        if not username or not hours or not name or not lastName or not status or not description:
            rows = db.execute("SELECT * FROM hoursRequests")
            return render_template("adminHours.html", table=rows, messages = "Register Error: The user didn't registered all data. Ask user to register data again and delete request")
        db.execute("INSERT INTO history (userID, username, name, lastName, hours, status, acceptanceStatus, description) VALUES(?, ?, ?, ?, ?, ?, ?, ?)", userID, username, name, lastName, hours, status, acceptanceStatus, description)
        data = db.execute("SELECT * FROM users WHERE id = ?", userID)
        oldHourStatus =  data[0]["hourStatus"]
        oldHours =  data[0]["hours"]
        if oldHourStatus == "Debt":
            oldHours = -1 * oldHours
        if status == "More":
            newHours = oldHours + hours
        else:
            newHours = oldHours - hours
        if newHours > 0:
            newStatus = "Spare"
        elif newHours < 0:
            newHours = newHours * -1
            newStatus = "Debt"
        elif newHours == 0:
            newStatus = "Balanced"
        db.execute("UPDATE users SET hours = ? WHERE id == ?", newHours, userID)
        db.execute("UPDATE users SET hourStatus = ? WHERE id == ?", newStatus, userID)
        db.execute("DELETE FROM  hoursRequests WHERE requestID = ?", requestID)
        rows = db.execute("SELECT * FROM hoursRequests")
        return render_template("adminHours.html", table=rows, messages = "Request Accepted: The request is now part of the user's history")
    else:
        # Here the user is told that the username exists
        rows = db.execute("SELECT id, username, name, lastName FROM newUsers")
        return render_template("adminUsers.html", table=rows, messages = "Register Error: The Username already exists. Delete the account and tell user to register again.")

@app.route("/deleteHourRequest", methods=["GET", "POST"])
@login_required
def deleteHourRequest():
    """Delete Hour Request"""
    if session["admin"]:
        session["external_user_id"] = None
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # This variables store the information of the user
        requestID = request.form.get("deleteRequestID")
        data = db.execute("SELECT * FROM hoursRequests WHERE requestID = ?", requestID)
        userID = data[0]["userID"]
        username = data[0]["username"]
        name = data[0]["name"]
        lastName = data[0]["lastName"]
        hours = data[0]["hours"]
        status = data[0]["status"]
        description = data[0]["description"]
        acceptanceStatus = "Rejected"
        db.execute("INSERT INTO history (userID, username, name, lastName, hours, status, acceptanceStatus, description) VALUES(?, ?, ?, ?, ?, ?, ?, ?)", userID, username, name, lastName, hours, status, acceptanceStatus, description)
        db.execute("DELETE FROM  hoursRequests WHERE requestID = ?", requestID)
        rows = db.execute("SELECT * FROM hoursRequests")
        return render_template("adminHours.html", table=rows, messages = "Request Rejected: The request is now part of the user's history")
    else:
        # Here the user is told that the username exists
        rows = db.execute("SELECT id, username, name, lastName FROM newUsers")
        return render_template("adminUss.html", table=rows, messages = "Register Error: The Username already exists. Delete the account and tell user to register again.")

@app.route("/deleteNewUsers", methods=["GET", "POST"])
@login_required
def deleteNewUsers():
    """Delete New User"""
    if session["admin"]:
        session["external_user_id"] = None
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # This variables store the information of the user
        id = request.form.get("deleteUserID")
        db.execute("DELETE FROM  newUsers WHERE id = ?", id)
        rows = db.execute("SELECT id, username, name, lastName FROM newUsers")
        return render_template("adminUsers.html", table=rows, messages ="Delete Complete: The new user got deleted succesfuly.")
    else:
        # Here the user is told that the username exists
         rows = db.execute("SELECT * FROM hoursRequests")
         return render_template("adminHours.html", table=rows)

@app.route("/deleteUsers", methods=["GET", "POST"])
@login_required
def deleteUsers():
    """Delete New User"""
    if session["admin"]:
        session["external_user_id"] = None
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # This variables store the information of the user
        id = request.form.get("deleteUserID")
        db.execute("DELETE FROM users WHERE id = ?", id)
        rows = db.execute("SELECT id, username, name, lastName, hourStatus, hours FROM users")
        return render_template("index.html", table=rows, messages = "Delete Complete: The new user got deleted succesfuly.")
    else:
        # Here the user is told that the username exists
        rows = db.execute("SELECT id, username, name, lastName, hourStatus, hours FROM users")
        return render_template("index.html", table=rows, messages = "Delete ERROR: The user couldn't get deleted.")

@app.route("/adminHours", methods=["GET", "POST"])
@login_required
def adminHours():
     if session["admin"]:
        session["external_user_id"] = None
        if request.method == "POST":
            requestID = request.form.get("requestID")
            userID = request.form.get("userID")
            username = request.form.get("username")
            name = request.form.get("name")
            lastName = request.form.get("lastName")
            hours = request.form.get("hours")
            status = request.form.get("status")
            order = request.form.get("order")
            direction = request.form.get("direction")
            input = "SELECT * FROM hoursRequests"
            if requestID or username or name or lastName or userID or hours or (status and status != "No Filter"):
                input = input + " WHERE "
            if requestID:
                input = input + "requestID = " + requestID
                if username or name or lastName or userID or hours or (status and status != "No Filter"):
                    input = input + " AND "
            if username:
                input = input + "username LIKE '%" + username + "%'"
                if name or lastName or userID or hours or (status and status != "No Filter"):
                    input = input + " AND "
            if name:
                input = input + "name LIKE '%" + name + "%'"
                if lastName or userID or hours or (status and status != "No Filter"):
                    input = input + " AND "
            if lastName:
                input = input + "lastName LIKE '%" + lastName + "%'"
                if userID or hours or (status and status != "No Filter"):
                    input = input + " AND "
            if userID:
                input = input + "userID = " + userID
                if hours or (status and status != "No Filter"):
                    input = input + " AND "
            if hours:
                input = input + "hours = " + hours
                if (status and status != "No Filter"):
                    input = input + " AND "
            if status and status != "No Filter":
                input = input + "status = '" + status + "'"
            if order and not direction:
                input = input + " ORDER BY " + order
            elif not order and direction:
                input = input + " ORDER BY requestID " + direction
            elif order and direction:
                input = input + " ORDER BY " + order + " " + direction
            rows = db.execute(input)
            #rows = db.execute("SELECT * FROM hoursRequests")
            return render_template("adminHours.html", table=rows)
        else:
            rows = db.execute("SELECT * FROM hoursRequests")
            return render_template("adminHours.html", table=rows)