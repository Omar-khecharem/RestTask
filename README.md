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
├── pom.xml
└── src/main/
    ├── java/com/example/springresttasks/
    │   ├── SpringRestTasksApplication.java
    │   ├── controller/TaskController.java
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
| DELETE | `/api/tasks/{id}` | Supprimer une tâche | 204 |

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

Un `id` envoyé par le client est ignoré. Le titre n'est pas validé à la création.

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

Réponse `204 No Content`, même si l'identifiant n'existe pas.

### Erreurs métier

| Code HTTP | Code | Cause |
|---|---|---|
| 404 | `E-001` | La tâche à modifier n'existe pas |
| 400 | `E-002` | Le titre est absent, vide ou composé d'espaces |

Exemple :

```json
{ "code": "E-001", "detail": "La tâche avec l'ID 99 n'existe pas." }
```

L'existence de la tâche est vérifiée avant le titre.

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

## Documentation Swagger

Avec l'application démarrée, ouvrez :

- Swagger UI : http://localhost:8080/swagger-ui.html
- Spécification OpenAPI : http://localhost:8080/v3/api-docs

Swagger UI peut accéder aux endpoints sans authentification pour la documentation ; les opérations API utilisent toujours HTTP Basic.

## Client Python

Le client Python est volontairement placé hors du projet Spring Boot :

```text
RestTask/
├── RestTask-spring/       Projet Maven Spring Boot
└── client_python.py       Client Python utilisant requests
```

Il sert à démontrer l'interopérabilité entre le service Java REST et un client externe. Il utilise HTTP Basic avec `admin` / `admin123`, puis exécute une séquence GET → POST → PUT → DELETE.

Depuis le dossier parent `RestTask`, installez la bibliothèque puis lancez le client :

```bash
pip install requests
python client_python.py
```

L'application Spring Boot doit être démarrée avant l'exécution du client.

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
- aucune authentification ni documentation OpenAPI ;
- aucun test unitaire.