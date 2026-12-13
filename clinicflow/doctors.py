from clinicflow.database import get_connection

def ajouter_doctor():
    first_name = input("first_name:")
    last_name = input("last_name:")
    email = input("email:")
    phone = input("phone:")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,name FROM specialties"
    cursor.execute(sql)
    specialties = cursor.fetchall()
    print("===specialties===")
    for i in specialties:
        print(i[0], "-" ,i[1])
    specialty_id = input("Select the specialty identifier: ")
    sql = """
    INSERT INTO doctors
    (first_name, last_name, email, phone,specialty_id)
    VALUES(%s,%s,%s,%s,%s)
    """
    valeurs = (first_name, last_name, email, phone, specialty_id)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("doctor ajouté avec succés")
    cursor.close()
    connection.close()

def modifier_doctor():
    id_doctor = input("donnez l'identifiant du doctor")
    first_name = input("first_name:")
    last_name = input("last_name:")
    email = input("email:")
    phone = input("phone:")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,name FROM specialties"
    cursor.execute(sql)
    specialties = cursor.fetchall()
    print("===specialties===")
    for i in specialties:
        print(i[0], "-" ,i[1])
    specialty_id = input("Select the specialty identifier: ")
    sql = """
    UPDATE doctors 
    SET first_name = %s,
        last_name = %s,
        email = %s,
        phone = %s,
        specialty_id = %s
    where id = %s
    """
    valeurs = (first_name,last_name,email,phone,specialty_id,id_doctor)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("doctor modifié avec succés")
    cursor.close()
    connection.close()

def rechercher_doctor():
    id_doctor = input("donnez l'identifiant du doctor")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT * FROM doctors WHERE id = %s"
    cursor.execute(sql,(id_doctor,))
    doctor = cursor.fetchone()
    if doctor:
        print("doctor trouvé")
        print(doctor)
    else:
        print("doctor introuvalble")
    cursor.close()
    connection.close()

def supprimer_doctor():
    id_doctor = input("donnez l'identifiant du doctor")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "DELETE FROM doctors WHERE id = %s"
    cursor.execute(sql,(id_doctor,))
    connection.commit()
    print("doctor supprimé")
    cursor.close()
    connection.close()

def afficher_doctor():
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT * FROM doctors"
    cursor.execute(sql)
    doctors = cursor.fetchall()
    for i in doctors:
        print(i)
    cursor.close()
    connection.close()

