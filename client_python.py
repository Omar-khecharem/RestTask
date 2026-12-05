"""Client Python du service REST de taches (TP Partie 2).

Chaque operation de l'API est encapsulee dans une fonction. Le script
execute le scenario CRUD puis une serie de tests de robustesse.
"""

import os
import sys

import requests

BASE_URL = os.environ.get(
    "TASKS_API_URL", "http://localhost:8080/api/tasks"
)
AUTH = ("admin", "admin123")
TIMEOUT = 10
JSON_HEADERS = {"Accept": "application/json", "Content-Type": "application/json"}
JSON_ACCEPT = {"Accept": "application/json"}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def get_tasks():
    """GET /api/tasks : retourne la liste des taches."""
    return requests.get(
        BASE_URL, auth=AUTH, headers=JSON_ACCEPT, timeout=TIMEOUT
    )


def create_task(titre, fait=False):
    """POST /api/tasks : cree une tache et retourne la reponse."""
    payload = {"titre": titre, "fait": fait}
    return requests.post(
        BASE_URL, auth=AUTH, headers=JSON_HEADERS, json=payload, timeout=TIMEOUT
    )


def update_task(task_id, titre, fait=False):
    """PUT /api/tasks/{id} : modifie une tache existante."""
    payload = {"titre": titre, "fait": fait}
    return requests.put(
        f"{BASE_URL}/{task_id}",
        auth=AUTH,
        headers=JSON_HEADERS,
        json=payload,
        timeout=TIMEOUT,
    )


def delete_task(task_id):
    """DELETE /api/tasks/{id} : supprime une tache."""
    return requests.delete(
        f"{BASE_URL}/{task_id}", auth=AUTH, headers=JSON_ACCEPT, timeout=TIMEOUT
    )


def afficher(label, response):
    """Affiche le code HTTP et le corps de la reponse."""
    corps = response.text.strip() or "<corps vide>"
    print(f"[{label}] HTTP {response.status_code} - {corps}")
    return response


def scenario_crud():
    print("=== Scenario CRUD ===")
    afficher("a. GET initial", get_tasks())

    creation = afficher("b. POST creation", create_task("Tache creee depuis Python"))
    creation.raise_for_status()
    task_id = creation.json()["id"]

    afficher("c. GET apres creation", get_tasks())
    afficher(
        "d. PUT modification",
        update_task(task_id, "Tache Python terminee", True),
    )
    afficher("e. GET apres modification", get_tasks())
    afficher("f. DELETE", delete_task(task_id))
    afficher("g. GET final", get_tasks())


def scenario_robustesse():
    print("\n=== Robustesse ===")

    afficher(
        "POST corps vide",
        requests.post(
            BASE_URL, auth=AUTH, headers=JSON_HEADERS, data="", timeout=TIMEOUT
        ),
    )
    afficher(
        "POST JSON mal forme",
        requests.post(
            BASE_URL,
            auth=AUTH,
            headers=JSON_HEADERS,
            data='{"titre": "sans virgule" "fait": true}',
            timeout=TIMEOUT,
        ),
    )
    afficher(
        "PUT sans propriete titre",
        requests.put(
            f"{BASE_URL}/1",
            auth=AUTH,
            headers=JSON_HEADERS,
            json={"fait": True},
            timeout=TIMEOUT,
        ),
    )
    afficher(
        "PUT titre null",
        requests.put(
            f"{BASE_URL}/1",
            auth=AUTH,
            headers=JSON_HEADERS,
            json={"titre": None, "fait": False},
            timeout=TIMEOUT,
        ),
    )
    afficher(
        "PUT titre vide",
        requests.put(
            f"{BASE_URL}/1",
            auth=AUTH,
            headers=JSON_HEADERS,
            json={"titre": "", "fait": False},
            timeout=TIMEOUT,
        ),
    )
    afficher("PUT /api/tasks/99", update_task(99, "Tache inexistante"))
    afficher("DELETE /api/tasks/99", delete_task(99))
    afficher(
        "GET avec Accept: text/xml",
        requests.get(
            BASE_URL, auth=AUTH, headers={"Accept": "text/xml"}, timeout=TIMEOUT
        ),
    )


def scenario_authentification():
    print("\n=== Authentification HTTP Basic ===")
    afficher(
        "GET sans identifiants",
        requests.get(BASE_URL, headers=JSON_ACCEPT, timeout=TIMEOUT),
    )


def main():
    try:
        scenario_crud()
        scenario_robustesse()
        scenario_authentification()
    except requests.exceptions.ConnectionError:
        print(
            "Service indisponible. Lancez d'abord l'API avec "
            "mvn spring-boot:run dans RestTask-spring/."
        )
        return 1
    except requests.exceptions.HTTPError as error:
        print(f"Echec HTTP inattendu : {error}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
