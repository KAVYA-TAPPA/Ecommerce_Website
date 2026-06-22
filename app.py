from flask import Flask, render_template, request, session
import mysql.connector
app = Flask(__name__)
app.secret_key = "kavya123"
cart_items = []

@app.route('/')
def home():
    username = session.get('username')
    return render_template('index.html', username=username)

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        db = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="Kavya@123",
            database="ecommerce_db"
        )

        cursor = db.cursor()

        sql = "SELECT * FROM users WHERE username=%s AND password=%s"
        values = (username, password)

        cursor.execute(sql, values)

        user = cursor.fetchone()

        if user:
            session['username'] = username
            return render_template('index.html', username=username)
        else:
            return "Invalid Username or Password"

    return render_template('login.html')
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        db = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="Kavya@123",
            database="ecommerce_db"
        )

        cursor = db.cursor()

        sql = "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)"
        values = (username, email, password)

        cursor.execute(sql, values)

        db.commit()

        return "Registration Successful!"

    return render_template('register.html')
@app.route('/cart')
def cart():

    total = sum(price for product, price in cart_items)

    return render_template(
        'cart.html',
        cart_items=cart_items,
        total=total
    )
@app.route('/add_to_cart/<product>')
def add_to_cart(product):

    prices = {
        "Laptop": 50000,
        "Mobile": 20000,
        "Headphones": 2000,
    }

    cart_items.append((product, prices[product]))

    total = sum(price for product, price in cart_items)

    return render_template(
    'cart.html',
    cart_items=cart_items,
    total=total
    )
@app.route('/remove/<product>')
def remove(product):

    for item in cart_items:
        if item[0] == product:
            cart_items.remove(item)
            break

    total = sum(price for product, price in cart_items)

    return render_template(
        'cart.html',
        cart_items=cart_items,
        total=total
    )
@app.route('/checkout')
def checkout():
    return render_template('checkout.html')
@app.route('/order_success')
def order_success():

    username = session.get('username')

    total = sum(price for product, price in cart_items)

    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Kavya@123",
        database="ecommerce_db"
    )

    cursor = db.cursor()

    sql = "INSERT INTO orders (username, total_amount) VALUES (%s, %s)"
    values = (username, total)

    cursor.execute(sql, values)

    db.commit()

    return render_template('order_success.html')
@app.route('/logout')
def logout():

    session.pop('username', None)

    return render_template('index.html')
@app.route('/search', methods=['POST'])
def search():

    product = request.form['product'].lower()

    if product == "laptop":
        return '''
        <img src="/static/images/laptop.jpg" width="200">
        <h3>Laptop</h3>
        <p>Price: ₹50,000</p>
        <a href="/add_to_cart/Laptop">
            <button>Add to Cart</button>
        </a>
        '''

    elif product == "mobile":
        return '''
        <img src="/static/images/mobile.webp" width="200">
        <h3>Mobile</h3>
        <p>Price: ₹20,000</p>
        <a href="/add_to_cart/Mobile">
            <button>Add to Cart</button>
        </a>
        '''

    elif product == "headphones":
        return '''
        <img src="/static/images/headphones.webp" width="200">
        <h3>Headphones</h3>
        <p>Price: ₹2,000</p>
        <a href="/add_to_cart/Headphones">
            <button>Add to Cart</button>
        </a>
        '''

    else:
        return "Product Not Found"
@app.route('/orders')
def orders():

    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Kavya@123",
        database="ecommerce_db"
    )

    cursor = db.cursor()

    username = session.get('username')

    cursor.execute(
    "SELECT * FROM orders WHERE username = %s",
    (username,)
    )

    all_orders = cursor.fetchall()

    return render_template(
        'orders.html',
        orders=all_orders
    )
    
if __name__ == '__main__':
    app.run(debug=True)