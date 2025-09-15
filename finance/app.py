import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from tempfile import mkdtemp
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

# Configure application
app = Flask(__name__)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Custom filter
app.jinja_env.filters["usd"] = usd

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///finance.db")

# Make sure API key is set
if not os.environ.get("API_KEY"):
    raise RuntimeError("API_KEY not set")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/", methods=["GET", "POST"])
@login_required
def index():
    # The username variable stores the username, it will be used to extract the information of the database
    username = db.execute("SELECT username FROM users WHERE id == ?", session["user_id"])
    # It needs some adjustments since the queries return dictionaries
    username = username[0]["username"]
    # The rows variable store the information of the user
    rows = db.execute(
        "SELECT symbol, name, SUM(shares) AS shares, price, SUM(total) AS total FROM purchases WHERE username = ? GROUP BY symbol", username)
    # totalSharesValue variable stores the amount of money that costs of all the shares the user own
    totalSharesValue = 0
    # For each row on the table, the totalSharesValue will be incremented by the total value
    for row in rows:
        totalSharesValue += row["total"]
    # userCash stores the amount of money the user owns
    userCash = db.execute("SELECT cash FROM users WHERE id == ?", session["user_id"])
    # As it happened to username, it also needs adjustments
    userCash = userCash[0]["cash"]
    # The total variable stores the value of the sum of the user's current cash and the value of the shares
    total = usd(userCash + totalSharesValue)
    # The userCash will also be sent with usd format
    userCash = usd(userCash)
    # Finally all the total values need to be shown with usd format
    for row in rows:
        row["total"] = usd(row["total"])
    # Here is where the website calls the index page
    return render_template("index.html", table=rows, total=total, userCash=userCash)


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    """Buy shares of stock"""
    # Most of the buy code occurs when the post method is called
    if request.method == "POST":
        # The symbol variable stores the value of the symbol
        symbol = request.form.get("symbol")
        # This try verifies that the user inserted an integer
        try:
            shares = int(request.form.get("shares"))
        except ValueError:
            return apology("The amount of shares is not an Integer", 400)
        row = lookup(symbol)
        if row == None:
            # I had a different solution for error handling, that is why there are returns commented around the code
            # return render_template("buy.html", message = 1)
            return apology("The stock inserted doesn't exist", 400)
        # Here the negative shares got discarted
        elif shares <= 0:
            return apology("The shares value is invalid", 400)
            # return render_template("buy.html", message = 2)
        # In the next lines of code, the values of the table will be stored.
        userCash = db.execute("SELECT cash FROM users WHERE id == ?", session["user_id"])
        userCash = userCash[0]["cash"]
        price = row["price"]
        total = price * shares
        if userCash > total:
            name = row["name"]
            newCash = userCash - total
            price = usd(price)
            symbol = row["symbol"]
            # This query makes sure the user isn't using another username
            username = db.execute("SELECT username FROM users WHERE id == ?", session["user_id"])
            username = username[0]["username"]
            # This query inserts the data of the purchase into the database
            db.execute("INSERT INTO purchases (username, symbol, name, shares, price, total) VALUES(?, ?, ?, ?, ?, ?)",
                       username, symbol, name, shares, price, total)
            # Here the cash of the user is updated
            db.execute("UPDATE users SET cash = ? WHERE id == ?", newCash, session["user_id"])
            # The following lines of code are for preparing the information of the index, I already explained what they do in the index function.
            username = db.execute("SELECT username FROM users WHERE id == ?", session["user_id"])
            username = username[0]["username"]
            rows = db.execute(
                "SELECT symbol, name, SUM(shares) AS shares, price, SUM(total) AS total FROM purchases WHERE username = ? GROUP BY symbol", username)
            totalSharesValue = 0
            for row in rows:
                totalSharesValue += row["total"]
            userCash = db.execute("SELECT cash FROM users WHERE id == ?", session["user_id"])
            userCash = userCash[0]["cash"]
            total = usd(userCash + totalSharesValue)
            userCash = usd(userCash)
            for row in rows:
                row["total"] = usd(row["total"])
            return render_template("index.html", table=rows, total=total, userCash=userCash,  message=1)
        # If the user couldn't afford the purchase, then a message is displayed
        else:
            return apology("The shares value is invalid", 400)
            # return render_template("buy.html", message = 3)
    else:
        # This is the code for displaying the buy.html when the method is GET
        return render_template("buy.html")


@app.route("/history")
@login_required
def history():
    """Show history of transactions"""
    # The history function is a query that will return all the information needed for the history.html website.
    username = db.execute("SELECT username FROM users WHERE id == ?", session["user_id"])
    username = username[0]["username"]
    rows = db.execute("SELECT symbol, name, shares, price, purchaseDate FROM purchases WHERE username = ?", username)
    return render_template("history.html", table=rows)


@app.route("/login", methods=["GET", "POST"])
def login():
    """Log user in"""

    # Forget any user_id
    session.clear()

    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":

        # Ensure username was submitted
        if not request.form.get("username"):
            return apology("must provide username", 403)

        # Ensure password was submitted
        elif not request.form.get("password"):
            return apology("must provide password", 403)

        # Query database for username
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))

        # Ensure username exists and password is correct
        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], request.form.get("password")):
            return apology("invalid username and/or password", 403)

        # Remember which user has logged in
        session["user_id"] = rows[0]["id"]

        # Redirect user to home page
        return redirect("/")

    # User reached route via GET (as by clicking a link or via redirect)
    else:
        return render_template("login.html")


@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    """Get stock quote."""
    # The following lines of code are executed when the request method is POST
    if request.method == "POST":
        # Here the symbol variable stores, the symbol the user sent
        symbol = request.form.get("symbol")
        # Here the symbol is verified
        row = lookup(symbol)
        if row == None:
            # If it doesn't exist then the user will be warned with a message
            return apology("The stock inserted doesn't exist", 400)
            # return render_template("quote.html", message = 1)
        else:
            # If it exists, then the code will display all the data
            return render_template("quoted.html", name=row["name"], price=usd(row["price"]), symbol=row["symbol"])
    # This code runs when the request method is GET
    else:
        return render_template("quote.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    """Register user"""
    # User reached route via POST (as by submitting a form via POST)
    if request.method == "POST":
        # This variables store the information of the user
        username = request.form.get("username")
        password = request.form.get("password")
        # This checks are important for a more secure password
        check1 = False
        check2 = False
        # Ensure username, password, and the password validation was submitted
        if not username or not password or not request.form.get("confirmation"):
            # apology(message = "All data must be filled", code=400)}
            return apology("All data must be filled", 400)
            # return render_template("register.html", message = 1)
        # Here it is ensuring that both passwords are the same
        elif password != request.form.get("confirmation"):
            return apology("The two passwords inserted are not the same", 400)
            # return render_template("register.html", message = 2)
        # Here the password is verified to have a letter and a number
        for character in password:
            if character.isdigit():
                check1 = True
            elif character.isalpha():
                check2 = True
        if check1 == False or check2 == False:
            # return render_template("register.html", message = 3)
            return apology("The password must at least have 1 letter and 1 number", 400)
        # This will verify if the username exists
        rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))
        # If the  username doesn't exist, then it will be obtained by the new user
        if len(rows) != 1:
            db.execute("INSERT INTO users (username, hash) VALUES(?, ?)", username, generate_password_hash(password))
            rows = db.execute("SELECT * FROM users WHERE username = ?", request.form.get("username"))
            # Here the code remembers which user has logged in
            session["user_id"] = rows[0]["id"]
            # Here the user is sent to the homepage
            return redirect("/")
        else:
            # Here the user is told that the username exists
            return apology("The Username already exists", 400)
            # return render_template("register.html", message = 4)
    # This is the code that runs when the reques method is GET
    else:
        return render_template("register.html", message=0)


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    """Sell shares of stock"""
    # First some information is stored in order to prevent the user from selling invalid shares
    username = db.execute("SELECT username FROM users WHERE id == ?", session["user_id"])
    username = username[0]["username"]
    table = db.execute(
        "SELECT symbol, name, SUM(shares) AS shares, price, SUM(total) AS total FROM purchases WHERE username = ? GROUP BY symbol", username)
    if request.method == "POST":
        # If there are no values inserted, the application tells the user to fill all the data
        if request.form.get("symbol") == None or request.form.get("shares") == None:
            return apology("Please fill all the data", 400)
            # return render_template("sell.html", message = 3, table = table)
        symbol = request.form.get("symbol")
        # Here the code verifies that the amount of shares is an integer
        try:
            shares = int(request.form.get("shares"))
        except ValueError:
            return apology("The amount of shares is not an Integer", 400)
        # Here the symbol is verified
        row = lookup(symbol)
        if row == None:
            return apology("The stock inserted doesn't exist.", 400)
            # return render_template("sell.html", message = 1, table = table)
        # Once again the shares are verified for negative values
        elif shares <= 0:
            return apology("The shares value is invalid.", 400)
            # return render_template("sell.html", message = 2, table = table)
        # This line of code checks that the user owns shares of the symbol
        exists = db.execute("SELECT COUNT(*) AS counter FROM purchases WHERE symbol = ? GROUP BY symbol", symbol)
        checkTable = False
        # If the used didn't own shares then it will be told by the application.
        if exists[0]["counter"] == None:
            return apology("The stock inserted doesn't exist or isn't owned.", 400)
            # return render_template("sell.html", message = 1, table = table)
        if exists[0]["counter"] > 0:
            checkTable = True
        if checkTable == False:
            return apology("The stock inserted doesn't exist or isn't owned.", 400)
            # return render_template("sell.html", message = 1, table = table)
        # This is moreless the same code in the buy function
        userCash = db.execute("SELECT cash FROM users WHERE id == ?", session["user_id"])
        userCash = userCash[0]["cash"]
        price = row["price"]
        total = price * shares
        # Here the user's amount of shares are checked
        userSharesAmount = db.execute(
            "SELECT SUM(shares) AS shares FROM purchases WHERE username = ? AND symbol = ?", username, symbol)
        if shares <= userSharesAmount[0]["shares"]:
            name = row["name"]
            # Now the amount of the cash of the user increments, since he is selling shares.
            newCash = userCash + total
            price = usd(price)
            symbol = row["symbol"]
            username = db.execute("SELECT username FROM users WHERE id == ?", session["user_id"])
            username = username[0]["username"]
            # Now the shares and total values will be stored as negative numbers, and from here on out everything is like the buy function.
            db.execute("INSERT INTO purchases (username, symbol, name, shares, price, total) VALUES(?, ?, ?, ?, ?, ?)",
                       username, symbol, name, -shares, price, -total)
            db.execute("UPDATE users SET cash = ? WHERE id == ?", newCash, session["user_id"])
            username = db.execute("SELECT username FROM users WHERE id == ?", session["user_id"])
            username = username[0]["username"]
            rows = db.execute(
                "SELECT symbol, name, SUM(shares) AS shares, price, SUM(total) AS total FROM purchases WHERE username = ? GROUP BY symbol", username)
            totalSharesValue = 0
            for row in rows:
                totalSharesValue += row["total"]
                userCash = db.execute("SELECT cash FROM users WHERE id == ?", session["user_id"])
                userCash = userCash[0]["cash"]
                total = usd(userCash + totalSharesValue)
                userCash = usd(userCash)
                for row in rows:
                    row["total"] = usd(row["total"])
                return render_template("index.html", table=rows, total=total, userCash=userCash,  message=2)
        else:
            return apology("The shares value is invalid.", 400)
           # return render_template("sell.html", message = 2, table = table)
    else:
        return render_template("sell.html", table=table)

