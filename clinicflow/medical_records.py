from clinicflow.database import get_connection

def ajouter_medical_record():
    diagnosis = input("diagnosis:")
    notes = input("notes:")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,first_name, last_name FROM patients"
    cursor.execute(sql)
    patients = cursor.fetchall()
    print("===patients===")
    for i in patients:
        print(i[0], "-" ,i[1], "-" ,i[2])
    patient_id = input("Select patient identifier: ")
    sql = 'SELECT id,first_name, last_name FROM doctors'
    cursor.execute(sql)
    doctors = cursor.fetchall()
    print("===doctors===")
    for i in doctors:
        print(i[0],"-", i[1], "-" ,i[2])
    doctor_id = input("Select the doctor identifier: ")
    sql = "SELECT id, appointment_time, appointment_date FROM appointments WHERE patient_id = %s AND doctor_id = %s"
    cursor.execute(sql,(patient_id,doctor_id))
    appointments = cursor.fetchall()
    print("===appointments===")
    for i in appointments:
        print(i[0], "-" , i[1], "-" ,i[2])
    appointment_id = input("Select the appointment identifier: ")

    sql = """
    INSERT INTO medical_records
    (diagnosis, notes, patient_id, doctor_id, appointment_id)
    VALUES(%s,%s,%s,%s,%s)
    """
    valeurs = (diagnosis, notes,patient_id, doctor_id, appointment_id )
    cursor.execute(sql,valeurs)
    connection.commit()
    print("medical_record ajouté avec succés")
    cursor.close()
    connection.close()

def modifier_medical_record():
    id_medical_record = input("donnez l'identifiant du medical_record")
    diagnosis = input("diagnosis:")
    notes = input("notes :")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,first_name, last_name FROM patients"
    cursor.execute(sql)
    patients = cursor.fetchall()
    print("===patients===")
    for i in patients:
        print(i[0], "-" ,i[1], "-" ,i[2])
    patient_id = input("Select patient identifier: ")
    sql = 'SELECT id,first_name, last_name FROM doctors'
    cursor.execute(sql)
    doctors = cursor.fetchall()
    print("===doctors===")
    for i in doctors:
        print(i[0],"-", i[1], "-" ,i[2])
    doctor_id = input("Select the doctor identifier: ")
    sql = "SELECT id, appointment_time, appointment_date FROM appointments WHERE patient_id = %s AND doctor_id = %s"
    cursor.execute(sql,(patient_id,doctor_id))
    appointments = cursor.fetchall()
    print("===appointments===")
    for i in appointments:
        print(i[0], "-" , i[1], "-" ,i[2])
    appointment_id = input("Select the appointment identifier: ")
    sql = """
    UPDATE medical_records
    SET diagnosis = %s,
        notes = %s,
        patient_id = %s,
        doctor_id = %s,
        appointment_id = %s
    where id = %s
    """
    valeurs = (diagnosis, notes, patient_id,doctor_id, appointment_id, id_medical_record)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("medical_record modifié avec succés")
    cursor.close()
    connection.close()

def rechercher_medical_record():
    id_medical_record = input("donnez l'identifiant du medical_record")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT * FROM medical_records WHERE id = %s"
    cursor.execute(sql,(id_medical_record,))
    medical_record = cursor.fetchone()
    if medical_record:
        print("medical_record trouvé")
        print(medical_record)
    else:
        print("medical_record introuvalble")
    cursor.close()
    connection.close()

def supprimer_medical_record():
    id_medical_record = input("donnez l'identifiant du medical_record")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "DELETE FROM medical_records WHERE id = %s"
    cursor.execute(sql,(id_medical_record,))
    connection.commit()
    print("medical_record supprimé")
    cursor.close()
    connection.close()

def afficher_medical_record():
    connection = get_connection()
    cursor = connection.cursor()
    sql = """
    SELECT
    medical_records.id,
    patients.first_name,
    patients.last_name,
    doctors.first_name,
    doctors.last_name,
    appointments.appointment_date,
    appointments.appointment_time,
    medical_records.diagnosis,
    medical_records.notes
FROM medical_records
JOIN doctors
    ON medical_records.doctor_id = doctors.id
JOIN patients
    ON medical_records.patient_id = patients.id
JOIN appointments
    ON medical_records.appointment_id = appointments.id;
"""
    cursor.execute(sql)
    medical_records = cursor.fetchall()
    for i in medical_records:
        print(
            "ID:", i[0],
            "| Patient:", i[1], i[2],
            "| Doctor:", i[3], i[4],
            "| Date:", i[5],
            "| Time:", i[6],
            "| Diagnosis:", i[7],
            "| Notes:", i[8]
        )

    cursor.close()
    connection.close()

