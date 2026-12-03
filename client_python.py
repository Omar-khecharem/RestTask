import requests

BASE_URL = "http://localhost:8080/api/tasks"
AUTH = ("admin", "admin123")
HEADERS = {"Accept": "application/json", "Content-Type": "application/json"}


def afficher_tasks():
    response = requests.get(BASE_URL, auth=AUTH, headers=HEADERS, timeout=10)
    response.raise_for_status()
    print("Tâches :", response.json())


if __name__ == "__main__":
    afficher_tasks()

    created = requests.post(
        BASE_URL,
        auth=AUTH,
        headers=HEADERS,
        json={"titre": "Tâche créée depuis Python", "fait": False},
        timeout=10,
    )
    created.raise_for_status()
    task = created.json()
    print("Créée :", task)

    updated = requests.put(
        f"{BASE_URL}/{task['id']}",
        auth=AUTH,
        headers=HEADERS,
        json={"titre": "Tâche Python terminée", "fait": True},
        timeout=10,
    )
    updated.raise_for_status()
    print("Modifiée :", updated.json())

    deleted = requests.delete(
        f"{BASE_URL}/{task['id']}",
        auth=AUTH,
        timeout=10,
    )
    deleted.raise_for_status()
    print("Supprimée :", deleted.status_code)
