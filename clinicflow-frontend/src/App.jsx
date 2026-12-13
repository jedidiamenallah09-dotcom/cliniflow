
import { useState } from "react";
import "./index.css";

export default function App() {
  const [page, setPage] = useState("Accueil");
  const [patients, setPatients] = useState([
    { id: 1, nom: "Amira Ben Ali", telephone: "22123456" },
    { id: 2, nom: "Youssef Trabelsi", telephone: "98123456" },
  ]);
  const [nom, setNom] = useState("");
  const [telephone, setTelephone] = useState("");

  const menu = ["Accueil", "Patients", "Médecins", "Rendez-vous", "Dossiers médicaux", "Factures"];

  function ajouterPatient(e) {
    e.preventDefault();
    if (!nom.trim() || !telephone.trim()) return;
    setPatients((anciens) => [...anciens, {
      id: Date.now(),
      nom: nom.trim(),
      telephone: telephone.trim()
    }]);
    setNom("");
    setTelephone("");
  }

  return (
    <div className="application">
      <aside className="sidebar">
        <h2 className="logo">✚ ClinicFlow</h2>
        <p className="menu-title">MENU PRINCIPAL</p>
        {menu.map((item) => (
          <button key={item}
            className={`menu-button ${page === item ? "active" : ""}`}
            onClick={() => setPage(item)}>
            {item}
          </button>
        ))}
        <div className="sidebar-bottom">Gestion médicale</div>
      </aside>

      <main className="main">
        <header className="topbar">
          <span>Administration / {page}</span>
          <span className="status">● Système actif</span>
        </header>

        <section className="content">
          <p className="eyebrow">ESPACE DE GESTION MÉDICALE</p>
          <h1>{page === "Accueil" ? "Tableau de bord" : page}</h1>
          <p className="subtitle">Bienvenue sur ClinicFlow, votre application de gestion de clinique.</p>

          {page === "Accueil" && (
            <div className="cards">
              <div className="card"><span>Patients</span><strong>{patients.length}</strong></div>
              <div className="card"><span>Médecins</span><strong>2</strong></div>
              <div className="card"><span>Rendez-vous</span><strong>4</strong></div>
            </div>
          )}

          {page === "Patients" && (
            <div className="panel">
              <h2>Gestion des patients</h2>
              <p>Ajouter un patient à la liste.</p>
              <form className="patient-form" onSubmit={ajouterPatient}>
                <input required placeholder="Nom complet" value={nom} onChange={(e) => setNom(e.target.value)} />
                <input required placeholder="Téléphone" value={telephone} onChange={(e) => setTelephone(e.target.value)} />
                <button className="primary" type="submit">+ Ajouter</button>
              </form>
              <div className="table-container">
                <table>
                  <thead><tr><th>ID</th><th>Nom du patient</th><th>Téléphone</th><th>Action</th></tr></thead>
                  <tbody>{patients.map((p) => (
                    <tr key={p.id}>
                      <td>{p.id === 1 || p.id === 2 ? p.id : "Nouveau"}</td>
                      <td>{p.nom}</td><td>{p.telephone}</td>
                      <td><button className="delete" onClick={() => setPatients((anciens) => anciens.filter((x) => x.id !== p.id))}>Supprimer</button></td>
                    </tr>
                  ))}</tbody>
                </table>
              </div>
            </div>
          )}

          {!["Accueil", "Patients"].includes(page) && (
            <div className="panel">
              <h2>{page}</h2>
              <p>Le module {page.toLowerCase()} sera développé ici.</p>
            </div>
          )}
        </section>
      </main>
    </div>
  );
}
