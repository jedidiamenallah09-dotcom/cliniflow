const BASE = "";

async function request(path, options = {}) {
  const res = await fetch(BASE + path, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.details ? `${data.error} : ${data.details}` : data.error || "Erreur serveur");
  return data;
}

export const api = {
  list: (t) => request(`/${t}`),
  get: (t, id) => request(`/${t}/${id}`),
  create: (t, body) => request(`/${t}`, { method: "POST", body: JSON.stringify(body) }),
  update: (t, id, body) => request(`/${t}/${id}`, { method: "PUT", body: JSON.stringify(body) }),
  remove: (t, id) => request(`/${t}/${id}`, { method: "DELETE" }),
};