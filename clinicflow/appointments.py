from clinicflow.database import get_connection

def ajouter_appointment():
    appointment_date = input("appointment date : ")
    appointment_time = input("appointment time : ")
    status = input("status : ")
    reason = input("reason : ")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,first_name,last_name FROM patients"
    cursor.execute(sql)
    patients = cursor.fetchall()
    for i in patients:
        print(i[0], "-" ,i[1],"-",i[2])
    patient_id = input("Select the patient identifier: ")
    sql = "SELECT id,first_name,last_name FROM doctors"
    cursor.execute(sql)
    doctors = cursor.fetchall()
    for i in doctors:
        print(i[0],"-",i[1],"-","-",i[2])
    doctor_id = input("Select the doctor identifier: ")
    sql = """
    INSERT INTO appointments
    (appointment_date,appointment_time,status,reason,patient_id,doctor_id)
    VALUES(%s,%s,%s,%s,%s,%s)
    """
    valeurs = (appointment_date,appointment_time,status,reason,patient_id,doctor_id)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("appointment ajouté avec succés")
    cursor.close()
    connection.close()

def modifier_appointment():
    id_appointment = input("donnez l'identifiant du appointment")
    appointment_date = input("appointment date : ")
    appointment_time = input("appointment time : ")
    status = input("status : ")
    reason = input("reason : ")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT id,first_name,last_name FROM patients"
    cursor.execute(sql)
    patients = cursor.fetchall()
    for i in patients:
        print(i[0], "-" ,i[1],"-",i[2])
    patient_id = input("Select the patient identifier: ")
    sql = "SELECT id,first_name,last_name FROM doctors"
    cursor.execute(sql)
    doctors = cursor.fetchall()
    for i in doctors:
        print(i[0],"-",i[1],"-",i[2])
    doctor_id = input("Select the doctor identifier: ")

    sql = """
    UPDATE appointments 
    SET appointment_date = %s,
        appointment_time = %s,
        status = %s,
        reason = %s,
        patient_id = %s,
        doctor_id = %s
    where id = %s
    """
    valeurs = (appointment_date,appointment_time,status,reason, patient_id,doctor_id,id_appointment)
    cursor.execute(sql,valeurs)
    connection.commit()
    print("appointment modifié avec succés")
    cursor.close()
    connection.close()

def rechercher_appointment():
    id_appointment = input("donnez l'identifiant du appointment")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "SELECT * FROM appointments WHERE id = %s"
    cursor.execute(sql,(id_appointment,))
    appointment = cursor.fetchone()
    if appointment:
        print("appointment trouvé")
        print(appointment)
    else:
        print("appointment introuvalble")
    cursor.close()
    connection.close()

def supprimer_appointment():
    id_appointment = input("donnez l'identifiant du appointment")
    connection = get_connection()
    cursor = connection.cursor()
    sql = "DELETE FROM appointments WHERE id = %s"
    cursor.execute(sql,(id_appointment,))
    connection.commit()
    print("appointment supprimé")
    cursor.close()
    connection.close()


def afficher_appointment():
    connection = get_connection()
    cursor = connection.cursor()

    sql = """
    SELECT
        doctors.first_name,
        doctors.last_name,
        specialties.name,
        appointments.appointment_date,
        appointments.status,
        appointments.appointment_time,
        patients.first_name,
        patients.last_name,
        appointments.id
    FROM appointments
    JOIN doctors
        ON appointments.doctor_id = doctors.id
    JOIN patients
        ON appointments.patient_id = patients.id
    JOIN specialties
        ON doctors.specialty_id = specialties.id
    """

    try:
        cursor.execute(sql)
        appointments = cursor.fetchall()

        for i in appointments:
            print(
                "ID:", i[8],
                "| Date:", i[3],
                "| Time:", i[5],
                "| Status:", i[4],
                "| Specialty:", i[2],
                "| Patient:", i[6], i[7],
                "| Doctor:", i[0], i[1]
            )
    finally:
        cursor.close()
        connection.close()

