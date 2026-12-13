from clinicflow.database import get_connection

def ajouter_service():
    name = input("name:")
    description= input("description:")
    price = input("price:")
    duration_minutes = input("duration_minutes:")
    connection = get_connection()
    cursor = connection.cursor()
    sql = """
    INSERT INTO services
    (name, description, price, duration_minutes)
    VALUES(%s,%s,%s,%s)
    """
    valeurs = (name,description,price,duration_minutes)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("service ajouté avec succés")
    cursor.close()
    connection.close()

def modifier_service():
    id_service = input("donnez l'identifiant du service")
    name = input("name:")
    description= input("description:")
    price = input("price:")
    duration_minutes = input("duration_minutes:")
    connection = get_connection()
    cursor = connection.cursor()
    sql = """
    UPDATE services 
    SET name = %s,
        description = %s,
        price = %s,
        duration_minutes = %s
    where id = %s
    """
    valeurs = (name, description,price,duration_minutes,id_service)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("service modifié avec succés")
    cursor.close()
    connection.close()

def rechercher_service():
    id_service = input("donnez l'identifiant du service")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT * FROM services WHERE id = %s"
    cursor.execute(sql,(id_service,))
    service = cursor.fetchone()
    if service:
        print("service trouvé")
        print(service)
    else:
        print("service introuvalble")
    cursor.close()
    connection.close()

def supprimer_service():
    id_service = input("donnez l'identifiant du service")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "DELETE FROM services WHERE id = %s"
    cursor.execute(sql,(id_service,))
    connection.commit()
    print("service supprimé")
    cursor.close()
    connection.close()

def afficher_service():
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT * FROM services"
    cursor.execute(sql)
    services = cursor.fetchall()
    for i in services:
        print(i)
    cursor.close()
    connection.close( )

