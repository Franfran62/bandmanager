# Bandmanager

## Installation en local

### Prerequis

- Docker Desktop (ou Docker Engine) avec Docker Compose
- Un terminal (macOS/Linux/WSL)

### Etapes

1) Cloner le projet puis se placer a la racine du repo.
2) Créer le fichier `.env` et ajuster les variables en se basant sur `.env.exemple`.
3) Lancer les conteneurs :
```bash
docker compose up -d --build
```
4) Il est possible de verifier les états de la db et de l'API :
- En s'assurant que les container sont bien en status "Healthy"
```bash
docker compose ps
```

### Accès rapide

#### API
- API : http://localhost:$API_PORT
- La doc swagger de l'API est disponible à "http://localhost:$API_PORT/docs"
- Un endpoint est disponible pour vérifier le bon fonctionnement : http://localhost:$API_PORT/ready 
- Les derniers logs de l'API sont accessible via : 
```bash
docker compose logs -f api    
```

#### DB
- DB : http://localhost:$DB_PORT (Servez-vous du .env.exemple pour définir les variables)
- Le projet utilise **Alembic** pour gérer les migrations et le versionning du schéma de la base PostgreSQL. 
```bash
# Créer une nouvelle migration à partir des modèles SQLAlchemy
alembic revision --autogenerate -m "Nom de la migration"

# Appliquer toutes les migrations non exécutées
alembic upgrade head

# Revenir d’une migration en arrière
alembic downgrade -1
```

