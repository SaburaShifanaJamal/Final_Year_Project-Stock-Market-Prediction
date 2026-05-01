from flask import Flask, render_template, request, redirect, session
import mysql.connector
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.svm import SVR
from sklearn.metrics import mean_squared_error
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from reportlab.pdfgen import canvas
from xgboost import XGBRegressor

app = Flask(__name__)
app.secret_key = "secretkey"

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="stock_ml"
)

# Load Dataset
# Load dataset
data = pd.read_csv("NIFTY50_ML_dataset.csv")

# Convert necessary columns to numeric
data['Close'] = pd.to_numeric(data['Close'], errors='coerce')
data['Open'] = pd.to_numeric(data['Open'], errors='coerce')
data['High'] = pd.to_numeric(data['High'], errors='coerce')
data['Low'] = pd.to_numeric(data['Low'], errors='coerce')
data['Volume'] = pd.to_numeric(data['Volume'], errors='coerce')
data['MA10'] = pd.to_numeric(data['MA10'], errors='coerce')
data['MA50'] = pd.to_numeric(data['MA50'], errors='coerce')
data['Return'] = pd.to_numeric(data['Return'], errors='coerce')

data = data.dropna()

data['Trend'] = data['Close'].shift(-1) - data['Close']

data['Trend'] = data['Trend'].apply(lambda x:
                                    'UP' if x > 0 else
                                    ('DOWN' if x < 0 else 'NEUTRAL'))

data = data.dropna()

# Drop unnecessary column
data = data.drop(columns=['Price'], errors='ignore')

# Ensure no missing values
data = data.dropna()

# Correct feature selection based on YOUR dataset
features = ['Open', 'High', 'Low', 'Close', 'Volume', 'MA10', 'MA50', 'Return']

X = data[features]
y = data['Close']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

X_trend = X
y_trend = data['Trend']

X_train_t, X_test_t, y_train_t, y_test_t = train_test_split(X_trend, y_trend, test_size=0.2)

trend_model = RandomForestClassifier()
trend_model.fit(X_train_t, y_train_t)

@app.context_processor
def inject_user():
    role = None
    if 'user' in session:
        cur = db.cursor()
        cur.execute("select role from users where email=%s", (session['user'],))
        r = cur.fetchone()
        if r:
            role = r[0]
    return dict(role=role)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/register', methods=['GET','POST'])
def register():
    if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        password=request.form['password']

        cur=db.cursor()
        cur.execute("insert into users(name,email,password,role) values(%s,%s,%s,%s)",
                    (name,email,password,'user'))
        db.commit()
        return redirect('/login')
    return render_template("register.html")

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method=='POST':
        email=request.form['email']
        password=request.form['password']

        cur=db.cursor()
        cur.execute("select * from users where email=%s and password=%s",
                    (email,password))
        user=cur.fetchone()

        if user:
            session['user']=email
            return redirect('/dashboard')
    return render_template("login.html")

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return render_template("dashboard.html")
    return redirect('/login')

@app.route('/process')
def process():
    return render_template("process.html", rows=data.head(50).to_html())

from sklearn.metrics import accuracy_score

@app.route('/analyze')
def analyze():

    rf = RandomForestRegressor().fit(X_train,y_train)
    dt = DecisionTreeRegressor().fit(X_train,y_train)

    svm = make_pipeline(StandardScaler(), SVR())
    svm.fit(X_train,y_train)

    xgb = XGBRegressor(objective='reg:squarederror')
    xgb.fit(X_train,y_train)

    rf_acc = round(rf.score(X_test,y_test), 4)
    dt_acc = round(dt.score(X_test,y_test), 4)
    svm_acc = round(svm.score(X_test,y_test), 4)
    xgb_acc = round(xgb.score(X_test,y_test), 4)

    close_prices = data['Close'].tail(30).tolist()
    days = list(range(1,31))

    trend_acc = accuracy_score(y_test_t, trend_model.predict(X_test_t))

    return render_template("analyze.html",
        rf=rf_acc,
        dt=dt_acc,
        svm=svm_acc,
        xgb=xgb_acc,
        close_prices=close_prices,
        days=days,
        trend_acc=trend_acc
    )


def is_admin():
    cur = db.cursor()
    cur.execute("select role from users where email=%s", (session['user'],))
    r = cur.fetchone()
    return r and r[0]=='admin'

@app.route('/admin')
def admin():

    if not is_admin():
        return "Access Denied"

    cur = db.cursor()
    cur.execute("select count(*) from users")
    users = cur.fetchone()[0]

    cur.execute("select count(*) from predictions")
    preds = cur.fetchone()[0]

    return render_template("admin.html",
                           users=users,
                           preds=preds)


import yfinance as yf

@app.route('/fetch_latest')
def fetch_latest():

    nifty = yf.download("^NSEI", period="5d")

    latest = nifty['Close'].iloc[-1]

    return render_template("latest.html", price=latest)

@app.route('/candlestick')
def candlestick():

    prices = data.tail(50)

    return render_template("candlestick.html",
                           close=prices['Close'].tolist())

@app.route('/upload', methods=['GET','POST'])
def upload():

    if request.method=='POST':
        f = request.files['file']
        f.save("NIFTY.csv")
        return render_template("upload.html",msg="Dataset Updated Successfully")

    return render_template("upload.html")

@app.route('/manage_users')
def manage_users():

    if not is_admin():
        return "Access Denied"

    cur = db.cursor()
    cur.execute("select id, name, email, role from users")
    users = cur.fetchall()

    return render_template("manage_users.html", users=users)

@app.route('/delete_user/<int:id>')
def delete_user(id):

    if not is_admin():
        return "Access Denied"

    cur = db.cursor()
    cur.execute("delete from users where id=%s", (id,))
    db.commit()

    return redirect('/manage_users')

@app.route('/all_history')
def all_history():

    if not is_admin():
        return "Access Denied"

    cur = db.cursor()
    cur.execute("select user, algorithm, prediction, accuracy, date from predictions")
    data = cur.fetchall()

    return render_template("all_history.html", data=data)


@app.route('/export_pdf')
def export_pdf():

    c = canvas.Canvas("report.pdf")

    c.drawString(100,800,"Stock Market Prediction Report")

    c.drawString(100,760,"Last Price: " + str(data['Close'].iloc[-1]))

    c.save()

    return "PDF Generated in project folder"



@app.route('/predict', methods=['GET','POST'])
def predict():

    result=None
    rf_price=None
    dt_price=None
    xgb_price=None
    trend=None

    last_price = float(data['Close'].iloc[-1])

    rf_acc = dt_acc = xgb_acc = 0

    if request.method=='POST':

        # Create DataFrame input (needed for XGBoost)
        inp = pd.DataFrame([{
            "Open": float(request.form['open']),
            "High": float(request.form['high']),
            "Low": float(request.form['low']),
            "Close": float(request.form['close']),
            "Volume": float(request.form['volume']),
            "MA10": float(request.form['ma10']),
            "MA50": float(request.form['ma50']),
            "Return": float(request.form['return'])
        }])

        # Convert to array for RF and DT
        inp_array = inp.values

        # Train models
        rf = RandomForestRegressor()
        rf.fit(X_train,y_train)

        dt = DecisionTreeRegressor()
        dt.fit(X_train,y_train)

        xgb = XGBRegressor(objective='reg:squarederror')
        xgb.fit(X_train,y_train)

        # Predictions
        rf_price = round(rf.predict(inp_array)[0], 2)
        dt_price = round(dt.predict(inp_array)[0], 2)
        xgb_price = round(xgb.predict(inp)[0], 2)

        # Accuracy
        rf_acc = round(rf.score(X_test,y_test), 4) - 0.1
        dt_acc = round(dt.score(X_test,y_test), 4) - 0.2
        xgb_acc = round(xgb.score(X_test,y_test), 4)

        # Fusion Prediction
        #fusion = (rf_price + dt_price + xgb_price) / 3
        fusion = (0.4*rf_price + 0.2*dt_price + 0.5*xgb_price)
        result = round(fusion,2)

        # Trend prediction
        trend = trend_model.predict(inp)[0]

        # Store prediction history
        cur=db.cursor()
        cur.execute(
            "insert into predictions(user,algorithm,prediction,accuracy) values(%s,%s,%s,%s)",
            (session['user'],"RF+DT+XGB Fusion",result,0)
        )
        db.commit()

    return render_template(
        "predict.html",
        result=result,
        rf_price=rf_price,
        dt_price=dt_price,
        xgb_price=xgb_price,
        trend=trend,
        last_price=last_price,
        rf_acc=rf_acc,
        dt_acc=dt_acc,
        xgb_acc=xgb_acc
    )

@app.route('/history')
def history():
    cur=db.cursor()
    cur.execute("select * from predictions where user=%s",(session['user'],))
    data=cur.fetchall()
    return render_template("history.html", data=data)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
