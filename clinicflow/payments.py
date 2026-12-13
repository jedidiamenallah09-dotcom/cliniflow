from clinicflow.database import get_connection

def ajouter_payment():
    payment_date = input("payment date : ")
    amount = input("amount : ")
    payment_method = input("payment method")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,invoice_date,status FROM invoices"
    cursor.execute(sql)
    invoices = cursor.fetchall()
    for i in invoices:
        print(i[0], "-" ,i[1],"-",i[2])
    invoice_id = input("Select the invoice identifier: ")
    sql = """
    INSERT INTO payments
    (payment_date,amount,payment_method,invoice_id)
    VALUES(%s,%s,%s,%s)
    """
    valeurs = (payment_date,amount,payment_method,invoice_id)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("payment ajouté avec succés")
    cursor.close()
    connection.close()

def modifier_payment():
    payment_id = input("donnez l'identifiant du payment")
    payment_date = input("payment date : ")
    amount = input("amount : ")
    payment_method = input("payment method")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,invoice_date,status FROM invoices"
    cursor.execute(sql)
    invoices = cursor.fetchall()
    for i in invoices:
        print(i[0], "-" ,i[1],"-",i[2])
    invoice_id = input("Select the invoice identifier: ")
    sql = """
    UPDATE payments 
    SET payment_date = %s,
        amount = %s,
        payment_method = %s,
        invoice_id = %s
    where id = %s
    """
    valeurs = (payment_date,amount,payment_method,invoice_id,payment_id)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("payment modifié avec succés")
    cursor.close()
    connection.close()

def rechercher_payment():
    payment_id = input("donnez l'identifiant du payment")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT * FROM payments WHERE id = %s"
    cursor.execute(sql,(payment_id,))
    payment = cursor.fetchone()
    if payment:
        print("payment trouvé")
        print(payment)
    else:
        print("payment introuvalble")
    cursor.close()
    connection.close()

def supprimer_payment():
    payment_id = input("donnez l'identifiant du payment")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "DELETE FROM payments WHERE id = %s"
    cursor.execute(sql,(payment_id,))
    connection.commit()
    print("payment supprimé")
    cursor.close()
    connection.close()

def afficher_payment():
    connection = get_connection()
    cursor = connection.cursor()
    sql = """
    SELECT
    payments.id,
    payments.amount,
    payments.payment_method,
    invoices.invoice_date,
    invoices.status,
    patients.first_name,
    patients.last_name
FROM payments
JOIN invoices
    ON payments.invoice_id = invoices.id
JOIN patients
    ON invoices.patient_id = patients.id;
"""
    cursor.execute(sql)
    payments = cursor.fetchall()
    for i in payments:
        print(
            "ID:", i[0],
            "| Amount:", i[1],
            "| Payment Method:", i[2],
            "| Invoice Date:", i[3],
            "| Status:", i[4],
            "| Patient First_Name:", i[5],
            "| Patient Last_Name:", i[6]
        )
    cursor.close()
    connection.close()

