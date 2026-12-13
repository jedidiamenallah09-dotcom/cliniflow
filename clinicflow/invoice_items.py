from clinicflow.database import get_connection


def ajouter_invoice_item():

    quantity = input("quantity: ")
    unit_price = input("unit price: ")
    connection = get_connection()
    cursor = connection.cursor()

    # Afficher les factures
    sql = "SELECT id, invoice_date, status FROM invoices"
    cursor.execute(sql)

    invoices = cursor.fetchall()

    print("=== INVOICES ===")

    for i in invoices:
        print(i[0], "-", i[1], "-", i[2])

    invoice_id = input("Select the invoice identifier: ")

    # Afficher les services
    sql = "SELECT id, name, price FROM services"
    cursor.execute(sql)

    services = cursor.fetchall()

    print("=== SERVICES ===")

    for i in services:
        print(i[0], "-", i[1], "-", i[2])

    service_id = input("Select the service identifier: ")

    sql = """
    INSERT INTO invoice_items
    (invoice_id, service_id, quantity, unit_price)
    VALUES (%s, %s, %s, %s)
    """

    valeurs = (
        invoice_id,
        service_id,
        quantity,
        unit_price
    )

    cursor.execute(sql, valeurs)
    connection.commit()

    print("Invoice item ajouté avec succès")

    cursor.close()
    connection.close()


def modifier_invoice_item():

    id_item = input("Donnez l'identifiant de l'Invoice item: ")

    quantity = input("quantity: ")
    unit_price = input("unit price: ")
    connection = get_connection()
    cursor = connection.cursor()

    sql = "SELECT id, invoice_date, status FROM invoices"
    cursor.execute(sql)

    invoices = cursor.fetchall()

    print("=== INVOICES ===")

    for i in invoices:
        print(i[0], "-", i[1], "-", i[2])

    invoice_id = input("Select the invoice identifier: ")

    sql = "SELECT id, name, price FROM services"
    cursor.execute(sql)

    services = cursor.fetchall()

    print("=== SERVICES ===")

    for i in services:
        print(i[0], "-", i[1], "-", i[2])

    service_id = input("Select the service identifier: ")

    sql = """
    UPDATE invoice_items
    SET invoice_id = %s,
        service_id = %s,
        quantity = %s,
        unit_price = %s
    WHERE id = %s
    """

    valeurs = (
        invoice_id,
        service_id,
        quantity,
        unit_price,
        id_item
    )

    cursor.execute(sql, valeurs)
    connection.commit()

    print("Invoice item modifié avec succès")

    cursor.close()
    connection.close()


def rechercher_invoice_item():

    id_item = input("Donnez l'identifiant de l'Invoice item: ")
    connection = get_connection()
    cursor = connection.cursor()

    sql = "SELECT * FROM invoice_items WHERE id = %s"

    cursor.execute(sql, (id_item,))

    item = cursor.fetchone()

    if item:
        print("Invoice item trouvé")
        print(item)
    else:
        print("Invoice item introuvable")

    cursor.close()
    connection.close()


def supprimer_invoice_item():

    id_item = input("Donnez l'identifiant de l'Invoice item: ")
    connection = get_connection()

    cursor = connection.cursor()

    sql = "DELETE FROM invoice_items WHERE id = %s"

    cursor.execute(sql, (id_item,))
    connection.commit()

    print("Invoice item supprimé")

    cursor.close()
    connection.close()


def afficher_invoice_items():
    connection = get_connection()
    cursor = connection.cursor()

    sql = """
    SELECT
        invoice_items.id,
        invoices.id,
        patients.first_name,
        patients.last_name,
        services.name,
        invoice_items.quantity,
        invoice_items.unit_price
    FROM invoice_items
    JOIN invoices
        ON invoice_items.invoice_id = invoices.id
    JOIN patients
        ON invoices.patient_id = patients.id
    JOIN services
        ON invoice_items.service_id = services.id
    """

    cursor.execute(sql)

    items = cursor.fetchall()

    for item in items:
        print(
            "ID:", item[0],
            "| Invoice:", item[1],
            "| Patient:", item[2], item[3],
            "| Service:", item[4],
            "| Quantity:", item[5],
            "| Unit Price:", item[6]
        )

    cursor.close()
    connection.close()