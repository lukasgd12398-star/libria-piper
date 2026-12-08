# Piper français pour Render — test

- Voix : `fr_FR-siwis-medium`
- Vitesse normale : `length_scale: 1.0`
- API publique protégée par `API_TOKEN`
- `GET /health`
- `POST /synthesize` avec `Authorization: Bearer ...` et JSON `{"text":"Bonjour"}`

## Render
Créer un Web Service depuis ce dépôt, runtime Docker, région Frankfurt, plan Free.
Ajouter la variable d'environnement `API_TOKEN` avec une valeur longue, aléatoire et privée.
Health Check Path : `/health`.

Ne jamais mettre `API_TOKEN` dans le HTML/JavaScript public. Le backend Libria devra appeler ce service en ajoutant le jeton côté serveur.

Attention : Render Free ne fournit que 512 MB RAM et 0,1 CPU. Piper peut dépasser cette limite ou être très lent. Ce déploiement est uniquement un test et sa réussite n'est pas garantie. Le service gratuit se met en veille après inactivité.
