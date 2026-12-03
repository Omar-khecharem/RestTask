# RestTask

Ce dossier contient les deux parties du TP de développement d'un service REST Spring Boot et de son client Python.

## Contenu

- `RestTask-spring/` : projet Maven Java/Spring Boot contenant l'API REST.
- `client_python.py` : programme Python externe qui consomme l'API avec la bibliothèque `requests`.

## Utilisation

1. Ouvrez un terminal dans `RestTask-spring/`.
2. Lancez l'API avec `mvn spring-boot:run`.
3. Vérifiez Swagger UI sur http://localhost:8080/swagger-ui.html.
4. Dans un autre terminal, revenez dans `RestTask/` et installez le client :

```bash
pip install requests
python client_python.py
```

Les identifiants HTTP Basic sont `admin` / `admin123`.
