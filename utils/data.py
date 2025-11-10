from flask import Blueprint, jsonify
import json
import os

# Creăm blueprint-ul
data_bp = Blueprint("data_bp", __name__)

# Calea către fișierul JSON
DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "products.json")
MENU_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "menu.json")
COMENZI_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "orders.json")
LIVRARI_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "livrari.json")
LIVRARI_DETALII_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "livrari-detalii.json")

@data_bp.route("/dashboard", methods=["GET"])
def get_dashboard_data():
    """
    Returnează conținutul fișierului data/products.json
    """
    if not os.path.exists(DATA_FILE):
        return jsonify({"error": "Fișierul products.json nu a fost găsit."}), 404

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return jsonify(data)
    except json.JSONDecodeError:
        return jsonify({"error": "Eroare la citirea fișierului JSON."}), 500
    
@data_bp.route("/menu", methods=["GET"])
def get_menu_data():
    if not os.path.exists(MENU_FILE):
        return jsonify({"error": "Fișierul menu.json nu a fost găsit."}), 404

    try:
        with open(MENU_FILE, "r", encoding="utf-8") as file:
            menu = json.load(file)
            return jsonify(menu)
    except json.JSONDecodeError:
        return jsonify({"error": "Eroare la citirea fișierului JSON."}), 500
    
@data_bp.route("/comenzi", methods=["GET"])
def get_comenzi_data():
    if not os.path.exists(COMENZI_FILE):
        return jsonify({"error": "Fișierul orders.json nu a fost găsit."}), 404

    try:
        with open(COMENZI_FILE, "r", encoding="utf-8") as file:
            comenzi = json.load(file)
            return jsonify(comenzi)
    except json.JSONDecodeError:
        return jsonify({"error": "Eroare la citirea fișierului JSON."}), 500

@data_bp.route("/livrari", methods=["GET"])
def get_livrari_data():
    if not os.path.exists(LIVRARI_FILE):
        return jsonify({"error": "Fișierul livrari.json nu a fost găsit."}), 404

    try:
        with open(LIVRARI_FILE, "r", encoding="utf-8") as file:
            livrari = json.load(file)
            return jsonify(livrari)
    except json.JSONDecodeError:
        return jsonify({"error": "Eroare la citirea fișierului JSON."}), 500
    
@data_bp.route("/livrari-detalii", methods=["GET"])
def get_livrari_detalii_data():
    if not os.path.exists(LIVRARI_DETALII_FILE):
        return jsonify({"error": "Fișierul livrari-detalii.json nu a fost găsit."}), 404

    try:
        with open(LIVRARI_DETALII_FILE, "r", encoding="utf-8") as file:
            livrari_detalii = json.load(file)
            return jsonify(livrari_detalii)
    except json.JSONDecodeError:
        return jsonify({"error": "Eroare la citirea fișierului JSON."}), 500