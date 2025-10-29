from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_session import Session
import uuid

app = Flask(__name__)
app.secret_key = 'replace-this-with-a-secure-random-key'
app.config['SESSION_TYPE'] = 'filesystem'
Session(app)

# Sample menu
MENU = [
    { 'id': 1, 'name': '牛肉漢堡', 'price': 150 },
    { 'id': 2, 'name': '雞腿堡', 'price': 130 },
    { 'id': 3, 'name': '薯條', 'price': 60 },
    { 'id': 4, 'name': '可樂', 'price': 40 },
    { 'id': 5, 'name': '沙拉', 'price': 80 }
]

def get_cart():
    return session.setdefault('cart', {})

@app.route('/')
def index():
    return render_template('index.html', menu=MENU)

@app.route('/add', methods=['POST'])
def add():
    item_id = int(request.form['item_id'])
    qty = int(request.form.get('qty', 1))
    cart = get_cart()
    cart.setdefault(str(item_id), 0)
    cart[str(item_id)] += qty
    session['cart'] = cart
    return redirect(url_for('index'))

@app.route('/cart')
def cart_view():
    cart = get_cart()
    items = []
    total = 0
    for k,v in cart.items():
        item = next((m for m in MENU if m['id']==int(k)), None)
        if item:
            subtotal = item['price'] * v
            items.append({'id':item['id'], 'name':item['name'], 'price':item['price'], 'qty':v, 'subtotal':subtotal})
            total += subtotal
    return render_template('cart.html', items=items, total=total)

@app.route('/update', methods=['POST'])
def update():
    cart = {}
    for k,v in request.form.items():
        if k.startswith('qty_'):
            item_id = k.split('_',1)[1]
            try:
                q = int(v)
            except:
                q = 0
            if q>0:
                cart[item_id] = q
    session['cart'] = cart
    return redirect(url_for('cart_view'))

@app.route('/checkout', methods=['POST'])
def checkout():
    cart = get_cart()
    if not cart:
        return redirect(url_for('index'))
    # create a simple order summary
    order_id = str(uuid.uuid4())[:8]
    items = []
    total = 0
    for k,v in cart.items():
        item = next((m for m in MENU if m['id']==int(k)), None)
        if item:
            subtotal = item['price'] * v
            items.append({'name':item['name'], 'price':item['price'], 'qty':v, 'subtotal':subtotal})
            total += subtotal
    # clear cart
    session['cart'] = {}
    return render_template('checkout.html', order_id=order_id, items=items, total=total)

@app.route('/api/menu')
def api_menu():
    return jsonify(MENU)

if __name__ == '__main__':
    # Run on all interfaces so devices on same LAN can access: http://<your-pc-ip>:5000
    app.run(host='0.0.0.0', port=5000, debug=True)