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

- API : http://localhost:$API_PORT
§ DB : http://localhost:$DB_PORT
- Les derniers logs de l'API sont accessible via : 
```bash
docker compose logs -f api    
```
