from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import json
import os
from utils.data import data_bp

# ✅ Aici pui calea exactă unde e buildul Angular
ANGULAR_BUILD_PATH = r"C:\Users\vasil\OneDrive\Desktop\Pizzaria\Pizzaria\dist\Pizzaria\browser"

app = Flask(__name__, static_folder=ANGULAR_BUILD_PATH, static_url_path='/')
# CORS(app)

app.register_blueprint(data_bp, url_prefix="/data")

# ---------- PATH către fișiere JSON ----------
DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')
PRODUCTS_FILE = os.path.join(DATA_DIR, 'products.json')
ORDERS_FILE = os.path.join(DATA_DIR, 'orders.json')

# ---------- FUNCȚII UTILE ----------
def read_json(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return json.load(f)

def write_json(filename, data):
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# ---------- API PRODUSE ----------
@app.route('/api/products', methods=['GET'])
def get_products():
    products = read_json(PRODUCTS_FILE)
    return jsonify(products)

@app.route('/api/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    products = read_json(PRODUCTS_FILE)
    product = next((p for p in products if p['id'] == product_id), None)
    if product:
        return jsonify(product)
    return jsonify({'message': 'Product not found'}), 404

# ---------- API COMENZI ----------
@app.route('/api/orders', methods=['GET'])
def get_orders():
    orders = read_json(ORDERS_FILE)
    return jsonify(orders)

@app.route('/api/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    orders = read_json(ORDERS_FILE)
    order = next((o for o in orders if o['id'] == order_id), None)
    if order:
        return jsonify(order)
    return jsonify({'message': 'Order not found'}), 404

# ---------- FRONTEND STATIC (Angular Build) ----------
@app.route('/')
@app.route('/dashboard')
@app.route('/<string:path>')
def serve_frontend(path=None):
    """
    Servește frontendul Angular pentru orice rută care nu e /api.
    """
    if path and os.path.exists(os.path.join(app.static_folder, path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')

# ---------- MAIN ----------
if __name__ == '__main__':
    app.run(debug=True)
