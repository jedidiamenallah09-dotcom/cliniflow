
from clinicflow.database import get_connection


def ajouter_patient():
    first_name = input("First name: ")
    last_name = input("Last name: ")
    email = input("Email: ")
    phone = input("Phone: ")
    date_of_birth = input("Date of birth (YYYY-MM-DD): ")
    adress = input("Address: ")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        sql = """
        INSERT INTO patients
        (first_name, last_name, email, phone, date_of_birth, adress)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        valeurs = (
            first_name, last_name, email,
            phone, date_of_birth, adress
        )

        cursor.execute(sql, valeurs)
        connection.commit()
        print("Patient ajouté avec succès.")

    except Exception as erreur:
        connection.rollback()
        print("Erreur lors de l'ajout :", erreur)

    finally:
        cursor.close()
        connection.close()


def modifier_patient():
    id_patient = input("Identifiant du patient : ")
    first_name = input("First name: ")
    last_name = input("Last name: ")
    email = input("Email: ")
    phone = input("Phone: ")
    date_of_birth = input("Date of birth (YYYY-MM-DD): ")
    adress = input("Address: ")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        sql = """
        UPDATE patients
        SET first_name = %s,
            last_name = %s,
            email = %s,
            phone = %s,
            date_of_birth = %s,
            adress = %s
        WHERE id = %s
        """

        valeurs = (
            first_name, last_name, email,
            phone, date_of_birth, adress, id_patient
        )

        cursor.execute(sql, valeurs)
        connection.commit()

        if cursor.rowcount > 0:
            print("Patient modifié avec succès.")
        else:
            print("Patient introuvable ou aucune modification.")

    except Exception as erreur:
        connection.rollback()
        print("Erreur lors de la modification :", erreur)

    finally:
        cursor.close()
        connection.close()


def rechercher_patient():
    id_patient = input("Identifiant du patient : ")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        sql = "SELECT * FROM patients WHERE id = %s"
        cursor.execute(sql, (id_patient,))
        patient = cursor.fetchone()

        if patient:
            print("Patient trouvé :")
            print(patient)
        else:
            print("Patient introuvable.")

    except Exception as erreur:
        print("Erreur lors de la recherche :", erreur)

    finally:
        cursor.close()
        connection.close()


def supprimer_patient():
    id_patient = input("Identifiant du patient : ")

    connection = get_connection()
    cursor = connection.cursor()

    try:
        sql = "DELETE FROM patients WHERE id = %s"
        cursor.execute(sql, (id_patient,))
        connection.commit()

        if cursor.rowcount > 0:
            print("Patient supprimé avec succès.")
        else:
            print("Patient introuvable.")

    except Exception as erreur:
        connection.rollback()
        print("Suppression impossible :", erreur)

    finally:
        cursor.close()
        connection.close()


def afficher_patient():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        sql = "SELECT * FROM patients ORDER BY id"
        cursor.execute(sql)
        patients = cursor.fetchall()

        if not patients:
            print("Aucun patient enregistré.")
            return

        for patient in patients:
            print(patient)

    except Exception as erreur:
        print("Erreur lors de l'affichage :", erreur)

    finally:
        cursor.close()
        connection.close()
