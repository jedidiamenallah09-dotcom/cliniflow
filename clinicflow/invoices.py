from clinicflow.database import get_connection

def ajouter_invoice():
    invoice_date = input("invoice date : ")
    status = input("status : ")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,first_name,last_name FROM patients"
    cursor.execute(sql)
    patients = cursor.fetchall()
    for i in patients:
        print(i[0], "-" ,i[1],"-",i[2])
    patient_id = input("Select the patient identifier: ")
    sql = """
    INSERT INTO invoices
    (invoice_date,status,patient_id)
    VALUES(%s,%s,%s)
    """
    valeurs = (invoice_date,status,patient_id)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("invoice ajouté avec succés")
    cursor.close()
    connection.close()

def modifier_invoice():
    id_invoice = input("donnez l'identifiant du invoice")
    invoice_date = input("invoice date : ")
    status = input("status : ")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,first_name,last_name FROM patients"
    cursor.execute(sql)
    patients = cursor.fetchall()
    for i in patients:
        print(i[0], "-" ,i[1],"-",i[2])
    patient_id = input("Select the patient identifier: ")
    sql = """
    UPDATE invoices 
    SET invoice_date = %s,
        status = %s,
        patient_id = %s
    where id = %s
    """
    valeurs = (invoice_date,status, patient_id,id_invoice)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("invoice modifié avec succés")
    cursor.close()
    connection.close()

def rechercher_invoice():
    id_invoice = input("donnez l'identifiant du invoice")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT * FROM invoices WHERE id = %s"
    cursor.execute(sql,(id_invoice,))
    invoice = cursor.fetchone()
    if invoice:
        print("invoice trouvé")
        print(invoice)
    else:
        print("invoice introuvalble")
    cursor.close()
    connection.close()

def supprimer_invoice():
    id_invoice = input("donnez l'identifiant du invoice")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "DELETE FROM invoices WHERE id = %s"
    cursor.execute(sql,(id_invoice,))
    connection.commit()
    print("invoice supprimé")
    cursor.close()
    connection.close()

def afficher_invoice():
    connection = get_connection()
    cursor = connection.cursor()
    sql = """
    SELECT
    invoices.id,
    invoices.invoice_date,
    invoices.status,
    invoice_items.quantity,
    invoice_items.unit_price,
    patients.last_name,
    patients.first_name,
    services.name
FROM invoices
JOIN patients
    ON invoices.patient_id = patients.id
JOIN invoice_items
    ON invoice_items.invoice_id = invoices.id
JOIN services
    ON invoice_items.service_id = services.id;
"""
    cursor.execute(sql)
    invoices = cursor.fetchall()
    for i in invoices:
        print(
            "ID:", i[0],
            "| Date:", i[1],
            "| Status:", i[2],
            "| Quantity:", i[3],
            "| Unit_Price:", i[4],
            "| Patient:", i[5], i[6],
            "| Service_Name:", i[7]
        )
    cursor.close()
    connection.close()

