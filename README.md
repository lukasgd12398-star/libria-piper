# Piper français pour Render

Configuration de test pour Render Web Service (Docker), avec la voix `fr_FR-siwis-medium` et vitesse normale (`length_scale: 1.0`).

## Fichiers
- `Dockerfile` : installe Piper et télécharge la voix française pendant la construction.
- `app.py` : démarre Piper en interne et expose une petite API protégée par jeton.

## Configuration Render
1. Crée un dépôt GitHub séparé pour ces fichiers (ne remplace pas le dépôt Libria).
2. Dans Render, crée un nouveau Web Service depuis ce dépôt.
3. Choisis l'offre Free uniquement pour le test.
4. Dans Environment, ajoute `API_TOKEN` avec une longue valeur aléatoire privée.
5. Le port est fourni automatiquement par Render via `PORT`.
6. Définis le Health Check Path sur `/health`, si Render demande un chemin.

## Tester
- `GET https://TON-SERVICE.onrender.com/health` doit répondre `{"status":"healthy"}`.
- `POST https://TON-SERVICE.onrender.com/synthesize`
- En-tête : `Authorization: Bearer TON_API_TOKEN`
- JSON : `{"text":"Bonjour, ceci est un test."}`
- Réponse : audio WAV.

## Important
- Ne publie jamais `API_TOKEN` dans le code HTML/JavaScript de Libria ni dans un dépôt public.
- Le backend Render de Libria devra appeler ce service en ajoutant le jeton côté serveur, via une variable d'environnement.
- Le plan gratuit Render est limité à 512 MB RAM et 0,1 CPU, avec mise en veille. Le démarrage ou la synthèse peuvent échouer si les ressources sont insuffisantes. Le déploiement n'est donc pas garanti.
- Aucun déploiement n'a été effectué par ce paquet. Ne clique pas sur Deploy avant d'avoir créé le dépôt séparé et ajouté le jeton.
