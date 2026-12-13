
from datetime import timedelta
from flask import Flask, jsonify, request
from flask.json.provider import DefaultJSONProvider
from flask_cors import CORS
import mysql.connector
from clinicflow.database import get_connection
from werkzeug.exceptions import HTTPException


class CustomJSON(DefaultJSONProvider):
    @staticmethod
    def default(o):
        if isinstance(o, timedelta):
            s = int(o.total_seconds())
            return f"{s//3600:02}:{s%3600//60:02}:{s%60:02}"
        return DefaultJSONProvider.default(o)


app = Flask(__name__)
app.json = CustomJSON(app)

CORS(app)

# Configuration commune des tables
TABLES = {
    "specialties": [
        "name",
        "description",
    ],
    "patients": [
        "first_name",
        "last_name",
        "email",
        "phone",
        "date_of_birth",
        "adress",
    ],
    "doctors": [
        "first_name",
        "last_name",
        "email",
        "phone",
        "specialty_id"
    ],
    "appointments":[
        "appointment_date",
        "appointment_time",
        "status",
        "reason",
        "patient_id",
        "doctor_id",
    ],
    "medical_records":[
        "diagnosis",
        "notes",
        "patient_id",
        "doctor_id",
        "appointment_id",
        "created_at",
    ],
    "invoice_items":[
        "quantity",
        "unit_price",
        "service_id",
        "invoice_id",
    ],
    "invoices":[
        "patient_id",
        "invoice_date",
        "status",
    ],
    "payments":[
        "amount",
        "payment_method",
        "payment_date",
        "invoice_id",
    ],
    "services":[
        "name",
        "description",
        "price",
        "duration_minutes",
    ]
    
}


def execute_query(sql, params=(), fetch=None):
    """Fonction commune pour communiquer avec MySQL."""
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(sql, params)

        if fetch == "all":
            return cursor.fetchall()

        if fetch == "one":
            return cursor.fetchone()

        conn.commit()
        return cursor.lastrowid

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


def get_table(table):
    """Vérifier qu'une table est autorisée."""
    if table not in TABLES:
        return None
    return TABLES[table]

@app.errorhandler(Exception)
def handle_any(e):
    if isinstance(e, HTTPException):
        return e
    print("ERREUR :", e)
    return jsonify({"error": str(e)}), 500


@app.errorhandler(mysql.connector.IntegrityError)
def handle_integrity(e):
    return jsonify({"error": "Doublon ou donnée liée à d'autres enregistrements", "details": str(e)}), 409


@app.errorhandler(mysql.connector.Error)
def handle_db(e):
    print("ERREUR MYSQL :", e)
    return jsonify({"error": "Erreur base de données", "details": str(e)}), 500

@app.route("/api/appointments/details")
def appointments_details():
    rows = execute_query("""
        SELECT a.id, a.appointment_date, a.appointment_time, a.status, a.reason,
               CONCAT(p.first_name, ' ', p.last_name) AS patient,
               CONCAT(d.first_name, ' ', d.last_name) AS doctor
        FROM appointments a
        JOIN patients p ON a.patient_id = p.id
        JOIN doctors d ON a.doctor_id = d.id
        ORDER BY a.appointment_date, a.appointment_time
    """, fetch="all")
    return jsonify(rows)

@app.route("/api/invoices/summary")
def invoices_summary():
    rows = execute_query("""
        SELECT i.id, i.invoice_date, i.status,
               CONCAT(p.first_name, ' ', p.last_name) AS patient,
               COALESCE(t.total, 0) AS total,
               COALESCE(pay.paid, 0) AS paid,
               COALESCE(t.total, 0) - COALESCE(pay.paid, 0) AS remaining
        FROM invoices i
        JOIN patients p ON i.patient_id = p.id
        LEFT JOIN (SELECT invoice_id, SUM(quantity * unit_price) AS total
                   FROM invoice_items GROUP BY invoice_id) t ON t.invoice_id = i.id
        LEFT JOIN (SELECT invoice_id, SUM(amount) AS paid
                   FROM payments GROUP BY invoice_id) pay ON pay.invoice_id = i.id
        ORDER BY i.id
    """, fetch="all")
    return jsonify(rows)

# Lire tous les enregistrements d'une table
@app.route("/api/<table>", methods=["GET"])
def get_all(table):
    columns = get_table(table)

    if columns is None:
        return jsonify({"error": "Table inconnue"}), 404

    rows = execute_query(
        f"SELECT id, {', '.join(columns)} FROM {table}",
        fetch="all",
    )
    return jsonify(rows)


# Lire un enregistrement par son ID
@app.route("/api/<table>/<int:record_id>", methods=["GET"])
def get_one(table, record_id):
    columns = get_table(table)

    if columns is None:
        return jsonify({"error": "Table inconnue"}), 404

    row = execute_query(
        f"SELECT id, {', '.join(columns)} "
        f"FROM {table} WHERE id = %s",
        (record_id,),
        fetch="one",
    )

    if row is None:
        return jsonify({"error": "Enregistrement introuvable"}), 404

    return jsonify(row)


# Ajouter un enregistrement
@app.route("/api/<table>", methods=["POST"])
def create_record(table):
    columns = get_table(table)

    if columns is None:
        return jsonify({"error": "Table inconnue"}), 404

    data = request.get_json(silent=True) or {}
    values = {key: data[key] for key in columns if key in data}

    if not values:
        return jsonify({"error": "Aucune donnée fournie"}), 400

    names = list(values.keys())
    placeholders = ", ".join(["%s"] * len(names))

    record_id = execute_query(
        f"INSERT INTO {table} ({', '.join(names)}) "
        f"VALUES ({placeholders})",
        tuple(values.values()),
    )

    return jsonify({
        "message": "Enregistrement créé",
        "id": record_id,
    }), 201


# Modifier un enregistrement
@app.route("/api/<table>/<int:record_id>", methods=["PUT"])
def update_record(table, record_id):
    columns = get_table(table)

    if columns is None:
        return jsonify({"error": "Table inconnue"}), 404

    data = request.get_json(silent=True) or {}
    values = {key: data[key] for key in columns if key in data}

    if not values:
        return jsonify({"error": "Aucune donnée valide"}), 400

    assignments = ", ".join(f"{key} = %s" for key in values)

    execute_query(
        f"UPDATE {table} SET {assignments} WHERE id = %s",
        tuple(values.values()) + (record_id,),
    )

    return jsonify({"message": "Enregistrement modifié"})


# Supprimer un enregistrement
@app.route("/api/<table>/<int:record_id>", methods=["DELETE"])
def delete_record(table, record_id):
    columns = get_table(table)

    if columns is None:
        return jsonify({"error": "Table inconnue"}), 404

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            f"DELETE FROM {table} WHERE id = %s",
            (record_id,),
        )

        if cursor.rowcount == 0:
            conn.rollback()
            return jsonify({"error": "Enregistrement introuvable"}), 404

        conn.commit()
        return jsonify({"message": "Enregistrement supprimé"})

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


@app.route("/")
def home():
    return jsonify({
        "message": "Bienvenue dans ClinicFlow",
        "status": "Application en marche",
    })


if __name__ == "__main__":
    app.run(debug=True)
