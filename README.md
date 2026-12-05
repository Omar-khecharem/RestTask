# spring-rest-tasks

API REST CRUD de gestion de tâches, développée avec **Spring Boot**. Les données sont stockées en mémoire.

## Sommaire

- [Technologies](#technologies)
- [Prérequis](#prérequis)
- [Installation et lancement](#installation-et-lancement)
- [Structure du projet](#structure-du-projet)
- [Architecture](#architecture)
- [Modèle de données](#modèle-de-données)
- [Référence de l'API](#référence-de-lapi)
- [Tests avec Postman](#tests-avec-postman)
- [Dépannage](#dépannage)
- [Limites](#limites)

## Technologies

| Outil | Version |
|---|---|
| Java | 17 ou plus |
| Spring Boot | 4.1.3 |
| Spring Web | gérée par Spring Boot |
| Maven | 3.6.3 ou plus |
| Spring Security | HTTP Basic |
| Springdoc OpenAPI | Swagger UI |
| Python | 3 + `requests` |

## Prérequis

Vérifiez votre installation :

```bash
java -version
mvn -version
```

Une connexion Internet est nécessaire au premier lancement pour télécharger les dépendances.

## Installation et lancement

Depuis le dossier du projet :

```bash
mvn spring-boot:run
```

Ou générez un JAR exécutable :

```bash
mvn clean package
java -jar target/spring-rest-tasks-0.0.1-SNAPSHOT.jar
```

L'API est disponible à l'adresse : http://localhost:8080/api/tasks

Pour arrêter l'application : `Ctrl + C`.

## Structure du projet

```
spring-rest-tasks/
├── .gitignore
├── README.md
├── client_python.py
├── pom.xml
└── src/main/
    ├── java/com/example/springresttasks/
    │   ├── SpringRestTasksApplication.java
    │   ├── config/OpenApiConfig.java
    │   ├── config/SecurityConfig.java
    │   ├── controller/TaskController.java
    │   ├── exception/GlobalExceptionHandler.java
    │   ├── model/ErrorMessage.java
    │   ├── model/Task.java
    │   └── service/TaskService.java
    └── resources/application.properties
```

## Architecture

```
Client HTTP  →  TaskController  →  TaskService  →  Liste en mémoire
```

| Composant | Rôle |
|---|---|
| `TaskController` | Reçoit les requêtes HTTP et choisit le code de réponse |
| `TaskService` | Gère la liste des tâches et l'attribution des identifiants |
| `Task` | Représente une tâche |
| `ErrorMessage` | Format commun des erreurs métier |

Configuration (`application.properties`) :

```properties
spring.application.name=spring-rest-tasks
server.port=8080
```

## Modèle de données

**Task**

| Champ | Type | Description |
|---|---|---|
| `id` | int | Attribué par le serveur |
| `titre` | String | Titre de la tâche |
| `fait` | boolean | État de la tâche (`false` par défaut) |

**ErrorMessage**

| Champ | Type | Description |
|---|---|---|
| `code` | String | Code de l'erreur |
| `detail` | String | Message explicatif |

Au démarrage, la liste contient une tâche :

```json
[{ "id": 1, "titre": "Acheter du café", "fait": false }]
```

## Référence de l'API

URL de base : `http://localhost:8080/api/tasks`

| Méthode | Chemin | Action | Réponses |
|---|---|---|---|
| GET | `/api/tasks` | Lister les tâches | 200 |
| POST | `/api/tasks` | Créer une tâche | 201 |
| PUT | `/api/tasks/{id}` | Modifier une tâche | 200, 400, 404 |
| DELETE | `/api/tasks/{id}` | Supprimer une tâche | 204, 404 |

Les exemples cURL sont écrits pour bash (Linux, macOS, Git Bash).

### Lister les tâches

```bash
curl -i http://localhost:8080/api/tasks
```

### Créer une tâche

```bash
curl -i -X POST http://localhost:8080/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"titre":"Finir le TP","fait":false}'
```

Réponse `201 Created` :

```json
{ "id": 2, "titre": "Finir le TP", "fait": false }
```

Un `id` envoyé par le client est ignoré. Le titre est obligatoire : un titre absent, `null` ou vide renvoie `400 Bad Request` (`E-002`).

### Modifier une tâche

```bash
curl -i -X PUT http://localhost:8080/api/tasks/2 \
  -H "Content-Type: application/json" \
  -d '{"titre":"TP terminé","fait":true}'
```

Réponse `200 OK` :

```json
{ "id": 2, "titre": "TP terminé", "fait": true }
```

La mise à jour remplace `titre` et `fait`. Si `fait` est absent, il devient `false`.

### Supprimer une tâche

```bash
curl -i -X DELETE http://localhost:8080/api/tasks/2
```

Réponse `204 No Content` si la tâche existe, `404 Not Found` (`E-001`) sinon.

### Erreurs

| Code HTTP | Code | Cause |
|---|---|---|
| 404 | `E-001` | La tâche à modifier ou supprimer n'existe pas |
| 400 | `E-002` | Le titre est absent, `null`, vide ou composé d'espaces |
| 400 | `E-003` | Corps de requête absent ou JSON mal formé |
| 406 | `E-004` | Format demandé par `Accept` non supporté (ex. `text/xml`) |
| 415 | `E-005` | `Content-Type` non supporté |

Exemple :

```json
{ "code": "E-001", "detail": "La tâche avec l'ID 99 n'existe pas." }
```

Pour un `PUT`, l'existence de la tâche est vérifiée avant le titre.

## Tests avec Postman

1. Créez une requête HTTP et choisissez la méthode.
2. Saisissez l'URL, par exemple `http://localhost:8080/api/tasks`.
3. Pour POST et PUT, sélectionnez **Body > raw > JSON** et saisissez le corps.
4. Cliquez sur **Send**, puis vérifiez le code HTTP et la réponse.

Scénario conseillé : GET → POST → PUT → DELETE → GET.

Toutes les requêtes HTTP nécessitent une authentification HTTP Basic :

```text
Utilisateur : admin
Mot de passe : admin123
```

Dans Postman, utilisez l'onglet **Authorization**, choisissez **Basic Auth**, puis saisissez ces identifiants.

## Partie 2 — Scénario de test et robustesse

Enchaînement de bout en bout (Basic Auth activé sur chaque requête) :

| Étape | Requête | Résultat attendu |
|---|---|---|
| a | GET `/api/tasks` | 200, la tâche par défaut `{"id":1,...}` est présente |
| b | POST `/api/tasks` `{"titre":"...","fait":false}` | 201, l'ID retourné vaut 2 |
| c | GET `/api/tasks` | 200, la nouvelle tâche apparaît |
| d | PUT `/api/tasks/2` `{"titre":"...","fait":true}` | 200, titre et état modifiés |
| e | GET `/api/tasks` | 200, la modification est visible |
| f | DELETE `/api/tasks/2` | 204, corps vide |
| g | GET `/api/tasks` | 200, la tâche créée n'apparaît plus |

Cas d'erreur :

| Requête | Code HTTP | Réponse / explication |
|---|---|---|
| POST corps vide | 400 | `E-003`, Spring ne peut pas désérialiser un corps absent |
| POST JSON mal formé (virgule oubliée) | 400 | `E-003`, Jackson lève `HttpMessageNotReadableException` |
| PUT sans propriété `titre` | 400 | `E-002`, le champ désérialisé vaut `null` |
| PUT `"titre": null` | 400 | `E-002`, même raison |
| PUT `"titre": ""` | 400 | `E-002`, chaîne vide ou blanche refusée |
| PUT `/api/tasks/99` | 404 | `E-001`, aucune tâche avec cet ID |
| DELETE `/api/tasks/99` | 404 | `E-001`, rien à supprimer |
| GET avec `Accept: text/xml` | 406 | Format non supporté, le serveur ne produit que du JSON |

Le `400` signale une requête mal formée ou invalide, le `404` une ressource
absente et le `406` un problème de négociation de contenu (et non de ressource).
L'en-tête `Accept` indique le format de représentation attendu par le client :
le service ne produisant que du JSON, il répond `406 Not Acceptable` pour
`text/xml`.

## Documentation Swagger

Avec l'application démarrée, ouvrez :

- Swagger UI : http://localhost:8080/swagger-ui.html
- Spécification OpenAPI : http://localhost:8080/v3/api-docs

Swagger UI peut accéder aux endpoints sans authentification pour la documentation ; les opérations API utilisent toujours HTTP Basic.

## Client Python

Le client Python est un programme externe à l'application Spring Boot, mais versionné à la racine du dépôt :

```text
spring-rest-tasks/
├── pom.xml
├── src/
├── README.md
└── client_python.py       Client Python utilisant requests
```

Il sert à démontrer l'interopérabilité entre le service Java REST et un client externe. Chaque opération est encapsulée dans une fonction (`get_tasks`, `create_task`, `update_task`, `delete_task`). Il utilise HTTP Basic avec `admin` / `admin123`, exécute la séquence GET → POST → PUT → DELETE, puis vérifie les cas d'erreur (corps vide, JSON mal formé, titre invalide, ID absent, `Accept: text/xml`, absence d'identifiants).

Depuis la racine du projet, installez la bibliothèque puis lancez le client :

```bash
pip install requests
python client_python.py
```

L'URL de l'API peut être changée avec la variable d'environnement `TASKS_API_URL` (par défaut `http://localhost:8080/api/tasks`). L'application Spring Boot doit être démarrée avant l'exécution du client.

## Dépannage

| Problème | Solution |
|---|---|
| `mvn` n'est pas reconnu | Installez Maven et ajoutez-le au `PATH` |
| `release version 17 not supported` | Installez un JDK 17+ et vérifiez `JAVA_HOME` |
| Port 8080 déjà utilisé | Changez `server.port` dans `application.properties` |
| Dépendances non téléchargées | Vérifiez la connexion, puis lancez `mvn -U clean package` |

## Limites

Projet pédagogique :

- les données sont perdues à chaque redémarrage ;
- le stockage n'est pas prévu pour des accès concurrents ;
- les identifiants HTTP Basic sont codés en dur dans la configuration ;
- aucun test unitaire automatisé.