const person = ["first_name", "last_name"];

export const resources = {
  patients: {
    label: "Patients",
    fields: [
      { name: "first_name", label: "Prénom", type: "text" },
      { name: "last_name", label: "Nom", type: "text" },
      { name: "email", label: "Email", type: "email" },
      { name: "phone", label: "Téléphone", type: "text" },
      { name: "date_of_birth", label: "Naissance", type: "date" },
      { name: "adress", label: "Adresse", type: "text" },
    ],
  },
  doctors: {
    label: "Médecins",
    fields: [
      { name: "first_name", label: "Prénom", type: "text" },
      { name: "last_name", label: "Nom", type: "text" },
      { name: "email", label: "Email", type: "email" },
      { name: "phone", label: "Téléphone", type: "text" },
      { name: "specialty_id", label: "Spécialité", type: "fk", source: "specialties", display: ["name"] },
    ],
  },
  specialties: {
    label: "Spécialités",
    fields: [
      { name: "name", label: "Nom", type: "text" },
      { name: "description", label: "Description", type: "text" },
    ],
  },
  appointments: {
    label: "Rendez-vous",
    fields: [
      { name: "appointment_date", label: "Date", type: "date" },
      { name: "appointment_time", label: "Heure", type: "time" },
      { name: "status", label: "Statut", type: "select", options: ["pending", "confirmed", "completed", "cancelled"] },
      { name: "reason", label: "Motif", type: "text" },
      { name: "patient_id", label: "Patient", type: "fk", source: "patients", display: person },
      { name: "doctor_id", label: "Médecin", type: "fk", source: "doctors", display: person },
    ],
  },
  medical_records: {
    label: "Dossiers médicaux",
    fields: [
      { name: "diagnosis", label: "Diagnostic", type: "text" },
      { name: "notes", label: "Notes", type: "text" },
      { name: "patient_id", label: "Patient", type: "fk", source: "patients", display: person },
      { name: "doctor_id", label: "Médecin", type: "fk", source: "doctors", display: person },
      { name: "appointment_id", label: "Rendez-vous", type: "fk", source: "appointments", display: ["appointment_date", "appointment_time"] },
    ],
  },
  services: {
    label: "Services",
    fields: [
      { name: "name", label: "Nom", type: "text" },
      { name: "description", label: "Description", type: "text" },
      { name: "price", label: "Prix", type: "number" },
      { name: "duration_minutes", label: "Durée (min)", type: "number" },
    ],
  },
  invoices: {
    label: "Factures",
    fields: [
      { name: "patient_id", label: "Patient", type: "fk", source: "patients", display: person },
      { name: "invoice_date", label: "Date", type: "date" },
      { name: "status", label: "Statut", type: "select", options: ["pending", "paid", "cancelled"] },
    ],
  },
  invoice_items: {
    label: "Lignes de facture",
    fields: [
      { name: "invoice_id", label: "Facture", type: "fk", source: "invoices", display: ["id", "invoice_date"] },
      { name: "service_id", label: "Service", type: "fk", source: "services", display: ["name"] },
      { name: "quantity", label: "Quantité", type: "number" },
      { name: "unit_price", label: "Prix unitaire", type: "number" },
    ],
  },
  payments: {
    label: "Paiements",
    fields: [
      { name: "invoice_id", label: "Facture", type: "fk", source: "invoices", display: ["id", "invoice_date"] },
      { name: "payment_date", label: "Date", type: "date" },
      { name: "amount", label: "Montant", type: "number" },
      { name: "payment_method", label: "Méthode", type: "select", options: ["cash", "card", "transfer"] },
    ],
  },
};