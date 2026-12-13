from patients import(
    ajouter_patient,
    modifier_patient,
    rechercher_patient,
    supprimer_patient,
    afficher_patient
)
from doctors import(
    ajouter_doctor,
    modifier_doctor,
    rechercher_doctor,
    supprimer_doctor,
    afficher_doctor
)
from appointments import (
    ajouter_appointment,
    modifier_appointment,
    rechercher_appointment,
    supprimer_appointment,
    afficher_appointment
)
from medical_records import(
    ajouter_medical_record,
    modifier_medical_record,
    rechercher_medical_record,
    supprimer_medical_record,
    afficher_medical_record
)
from services import(
    ajouter_service,
    modifier_service,
    rechercher_service,
    supprimer_service,
    afficher_service
)
from invoices import(
    ajouter_invoice,
    modifier_invoice,
    rechercher_invoice,
    supprimer_invoice,
    afficher_invoice
)
from payments import(
    ajouter_payment,
    modifier_payment,
    rechercher_payment,
    supprimer_payment,
    afficher_payment
)
from invoice_items import (
    ajouter_invoice_item,
    modifier_invoice_item,
    rechercher_invoice_item,
    supprimer_invoice_item,
    afficher_invoice_items
)
while True:
    print("===clinicflow===")
    print("1. Patients")
    print("2. Doctors")
    print("3. Appointments")
    print("4. Medical-records")
    print("5. Services")
    print("6. Payments")
    print("7. Invoices")
    print("8.Invoices_items")
    print("0. Quit")
    choice = input("your choice")
    if choice not in["0","1","2","3","4","5","6","7","8"]:
        print("Invalid choice, Please choose between 0 and 8.")
        continue
    if choice == "0":
        print("Closure of ClinicFlow...")
        break
    if choice == "1":
        while True:
            print("===Patient Management===")
            print("1. Add a patient")
            print("2. Edit a patient")
            print("3. Search for a patient")
            print("4. Delete patient")
            print("5. Show all patients")
            print("0. Return to the main menu")
            choice1 = input("your choice")
            if choice1 not in["0","1","2","3","4","5"]:
                print("Invalid choice, Please choose between 0 and 5.")
                continue
            if choice1 =="0":
                break
            if choice1 == "1":
                ajouter_patient()
            elif choice1 == "2":
                modifier_patient()
            elif choice1 == "3":
                rechercher_patient()
            elif choice1 == "4":
                supprimer_patient()
            elif choice1 == "5":
                afficher_patient()

    elif choice == "2":
        while True:
            print("===DOCTOR Management===")
            print("1. Add a doctor")
            print("2. Edit a doctor")
            print("3. Search for a doctor")
            print("4. Delete doctor")
            print("5. Show all doctors")
            print("0. Return to the main menu")
            choice1 = input("your choice")
            if choice1 not in["0","1","2","3","4","5"]:
                print("Invalid choice, Please choose between 0 and 5.")
                continue
            if choice1 =="0":
                break
            if choice1 == "1":
                ajouter_doctor()
            elif choice1 == "2":
                modifier_doctor()
            elif choice1 == "3":
                rechercher_doctor()
            elif choice1 == "4":
                supprimer_doctor()
            elif choice1 == "5":
                afficher_doctor()
        
    elif choice == "3":
        while True:
            print("=== Appointments Management ===")
            print("1. Add an appointment")
            print("2. Edit an appointment")
            print("3. Search for an appointment")
            print("4. Delete an appointment")
            print("5. Show all appointments")
            print("0. Return to the main menu")

            choice1 = input("your choice: ")

            if choice1 not in ["0", "1", "2", "3", "4", "5"]:
                print("Invalid choice. Please choose between 0 and 5.")
                continue

            if choice1 == "0":
                break

            if choice1 == "1":
                ajouter_appointment()
            elif choice1 == "2":
                modifier_appointment()
            elif choice1 == "3":
                rechercher_appointment()
            elif choice1 == "4":
                supprimer_appointment()
            elif choice1 == "5":
                afficher_appointment()
    elif choice == "4":
        while True:
            print("=== Medical_records Management ===")
            print("1. Add a medical_record")
            print("2. Edit a medical_record")
            print("3. Search for medical_record")
            print("4. Delete  medical_record")
            print("5. Show all medical_records")
            print("0. Return to the main menu")
        
            choice1 = input("your choice: ")
        
            if choice1 not in ["0", "1", "2", "3", "4", "5"]:
                print("Invalid choice. Please choose between 0 and 5.")
                continue
        
            if choice1 == "0":
                break
        
            if choice1 == "1":
                ajouter_medical_record()
            elif choice1 == "2":
                modifier_medical_record()
            elif choice1 == "3":
                rechercher_medical_record()
            elif choice1 == "4":
                supprimer_medical_record()
            elif choice1 == "5":
                afficher_medical_record()
    elif choice == "5":
        while True:
            print("=== Services Management ===")
            print("1. Add a service")
            print("2. Edit a service")
            print("3. Search for service")
            print("4. Delete  service")
            print("5. Show all services")
            print("0. Return to the main menu")
                
            choice1 = input("your choice: ")
                
            if choice1 not in ["0", "1", "2", "3", "4", "5"]:
                print("Invalid choice. Please choose between 0 and 5.")
                continue
                
            if choice1 == "0":
                break
                
            if choice1 == "1":
                ajouter_service()
            elif choice1 == "2":
                modifier_service()
            elif choice1 == "3":
                rechercher_service()
            elif choice1 == "4":
                supprimer_service()
            elif choice1 == "5":
                afficher_service()
    elif choice == "7":
        while True:
            print("===Invoice Management===")
            print("1. Add an invoice")
            print("2. Edit an invoice")
            print("3. Search for an invoice")
            print("4. Delete invoice")
            print("5. Show all invoices")
            print("0. Return to the main menu")
            choice1 = input("your choice")
            if choice1 not in["0","1","2","3","4","5"]:
                print("Invalid choice, Please choose between 0 and 5.")
                continue
            if choice1 =="0":
                break
            if choice1 == "1":
                ajouter_invoice()
            elif choice1 == "2":
                modifier_invoice()
            elif choice1 == "3":
                rechercher_invoice()
            elif choice1 == "4":
                supprimer_invoice()
            elif choice1 == "5":
                afficher_invoice()
    elif choice == "6":
        while True:
            print("===Payment Management===")
            print("1. Add a payment")
            print("2. Edit a payment")
            print("3. Search for a payment")
            print("4. Delete payment")
            print("5. Show all payments")
            print("0. Return to the main menu")
            choice1 = input("your choice")
            if choice1 not in["0","1","2","3","4","5"]:
                print("Invalid choice, Please choose between 0 and 5.")
                continue
            if choice1 =="0":
                break
            if choice1 == "1":
                ajouter_payment()
            elif choice1 == "2":
                modifier_payment()
            elif choice1 == "3":
                rechercher_payment()
            elif choice1 == "4":
                supprimer_payment()
            elif choice1 == "5":
                afficher_payment()
    elif choice == "8":
            while True:
                print("===Invoices_items Management===")
                print("1. Add a invoice_item")
                print("2. Edit a invoice_item")
                print("3. Search for a invoice_item")
                print("4. Delete invoice_item")
                print("5. Show all invoices_items")
                print("0. Return to the main menu")
                choice1 = input("your choice")
                if choice1 not in["0","1","2","3","4","5"]:
                    print("Invalid choice, Please choose between 0 and 5.")
                    continue
                if choice1 =="0":
                    break
                if choice1 == "1":
                    ajouter_invoice_item()
                elif choice1 == "2":
                    modifier_invoice_item()
                elif choice1 == "3":
                    rechercher_invoice_item()
                elif choice1 == "4":
                    supprimer_invoice_item()
                elif choice1 == "5":
                    afficher_invoice_items()
    