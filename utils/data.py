import os
from flask import Blueprint, jsonify,request
from db import get_db_connection
from werkzeug.utils import secure_filename

data_bp = Blueprint("data_bp", __name__)

# ---------------------------
# DASHBOARD
# ---------------------------
@data_bp.route("/dashboard", methods=["GET"])
def get_dashboard_data():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        # Recent orders (ultimele 5)
        cur.execute("""
            SELECT id, client, total, status_ro, status_en 
            FROM orders 
            ORDER BY id DESC 
            LIMIT 5;
        """)
        recent_orders = [
            {
                "id": row[0],
                "client": row[1],
                "total": row[2],
                "statusRo": row[3],
                "statusEn": row[4]
            }
            for row in cur.fetchall()
        ]

        # Stats
        cur.execute("SELECT COUNT(*) FROM orders WHERE status_ro = 'Preluată';")
        active_orders = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM orders WHERE status_ro = 'Finalizată';")
        finished_orders = cur.fetchone()[0]

        cur.execute("SELECT COUNT(*) FROM orders;")
        total_orders = cur.fetchone()[0]

        conn.close()

        return jsonify({
            "recentOrders": recent_orders,
            "stats": {
                "activeOrders": active_orders,
                "finishedOrders": finished_orders,
                "totalOrders": total_orders
            }
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------------------
# MENU
# ---------------------------
@data_bp.route("/menu", methods=["GET"])
def get_menu_data():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT id, name_ro, name_en, price, description_ro, description_en, image 
            FROM menu;
        """)

        menu = [
            {
                "id": row[0],
                "nameRo": row[1],
                "nameEn": row[2],
                "price": row[3],
                "descriptionRo": row[4],
                "descriptionEn": row[5],
                "image": row[6]
            }
            for row in cur.fetchall()
        ]

        conn.close()
        return jsonify(menu)

    except Exception as e:
        return jsonify({"error": str(e)}), 500



UPLOAD_FOLDER = 'static/images'  # folder unde se salvează imaginile
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# ---------------------------
# ADAUGĂ PRODUS ÎN MENIU
# ---------------------------
@data_bp.route("/menu", methods=["POST"])
def add_menu_item():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        # Date din form
        name_ro = request.form['name_ro']
        name_en = request.form['name_en']
        price = request.form['price']
        description_ro = request.form.get('description_ro', '')
        description_en = request.form.get('description_en', '')

        # Imagine
        image_file = request.files.get('image')
        if image_file:
            filename = secure_filename(image_file.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            image_file.save(filepath)
        else:
            filename = ''

        cur.execute("""
            INSERT INTO menu (name_ro, name_en, price, description_ro, description_en, image)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (name_ro, name_en, price, description_ro, description_en, filename))

        conn.commit()
        conn.close()
        return jsonify({"message": "Produs adăugat cu succes!"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------------------
# ȘTERGE PRODUS DIN MENIU
# ---------------------------
@data_bp.route("/menu/<int:item_id>", methods=["DELETE"])
def delete_menu_item(item_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM menu WHERE id=%s", (item_id,))
        conn.commit()
        conn.close()
        return jsonify({"message": "Produs șters cu succes!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------------------
# ACTUALIZEAZĂ PRODUS ÎN MENIU
# ---------------------------
@data_bp.route("/menu/<int:item_id>", methods=["PUT"])
def update_menu_item(item_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        name_ro = request.form['name_ro']
        name_en = request.form['name_en']
        price = request.form['price']
        description_ro = request.form.get('description_ro', '')
        description_en = request.form.get('description_en', '')

        image_file = request.files.get('image')
        if image_file:
            filename = secure_filename(image_file.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            image_file.save(filepath)
            cur.execute("""
                UPDATE menu 
                SET name_ro=%s, name_en=%s, price=%s, description_ro=%s, description_en=%s, image=%s 
                WHERE id=%s
            """, (name_ro, name_en, price, description_ro, description_en, filename, item_id))
        else:
            cur.execute("""
                UPDATE menu 
                SET name_ro=%s, name_en=%s, price=%s, description_ro=%s, description_en=%s
                WHERE id=%s
            """, (name_ro, name_en, price, description_ro, description_en, item_id))

        conn.commit()
        conn.close()
        return jsonify({"message": "Produs actualizat cu succes!"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------------------
# COMENZI
# ---------------------------
@data_bp.route("/comenzi", methods=["GET"])
def get_comenzi_data():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT id, client, total, status_ro, status_en 
            FROM orders;
        """)

        comenzi = [
            {
                "id": row[0],
                "client": row[1],
                "total": row[2],
                "statusRo": row[3],
                "statusEn": row[4]
            }
            for row in cur.fetchall()
        ]

        conn.close()
        return jsonify(comenzi)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------------------
# LIVRĂRI
# ---------------------------
@data_bp.route("/livrari", methods=["GET"])
def get_livrari_data():
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT id, client, address, status_ro, status_en 
            FROM deliveries;
        """)

        livrari = [
            {
                "id": row[0],
                "client": row[1],
                "address": row[2],
                "statusRo": row[3],
                "statusEn": row[4]
            }
            for row in cur.fetchall()
        ]

        conn.close()
        return jsonify(livrari)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ---------------------------
# LIVRĂRI DETALII
# ---------------------------
@data_bp.route("/livrari-detalii/<int:delivery_id>", methods=["GET"])
def get_livrari_detalii(delivery_id):
    try:
        conn = get_db_connection()
        cur = conn.cursor()

        # Preluăm livrarea
        cur.execute("""
            SELECT id, client, status_ro, status_en
            FROM deliveries
            WHERE id = %s;
        """, (delivery_id,))
        delivery = cur.fetchone()
        if not delivery:
            return jsonify({"error": "Livrarea nu a fost găsită"}), 404

        delivery_data = {
            "id": delivery[0],
            "client": delivery[1],
            "statusRo": delivery[2],
            "statusEn": delivery[3],
            "items": []
        }

        # Preluăm articolele și calculăm totalul
        cur.execute("""
            SELECT name, name_ro, name_en, quantity, price, image
            FROM delivery_items
            WHERE delivery_id = %s;
        """, (delivery_id,))
        items = cur.fetchall()

        total = 0
        for row in items:
            delivery_data["items"].append({
                "name": row[0],
                "nameRo": row[1],
                "nameEn": row[2],
                "quantity": row[3],
                "price": row[4],
                "image": row[5]
            })
            total += row[3] * row[4]  # quantity * price

        delivery_data["total"] = total

        conn.close()
        return jsonify(delivery_data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500
