# Audit Trail : politique de logging de l'API Iris

## 1. Quelles données sont loggées ?

Chaque appel à l'endpoint `/predict` génère une ligne JSON dans `logs/audit.jsonl` (format JSON Lines) :

| Champ | Description | Forme |
|---|---|---|
| request_id | Identifiant unique de la requête, renvoyé au client dans le header `X-Request-ID` | UUID v4 |
| timestamp | Date et heure de la prédiction | ISO 8601 UTC |
| model_version | Version du modèle utilisé | ex. iris-v1 |
| mlflow_run_id | Run MLflow d'entraînement du modèle | ID MLflow |
| git_sha | Commit Git du code ayant produit le modèle | SHA Git |
| input_hash | Empreinte des features d'entrée | SHA-256 hex |
| prediction | Classe prédite | entier |
| confidence | Probabilité de la classe prédite | float |
| latency_ms | Temps de calcul de la prédiction | entier (ms) |
| user_id_pseudo | Identifiant utilisateur pseudonymisé | HMAC-SHA256 hex |

**Données non stockées** (principe de minimisation) :
- l'input brut : seul son hash SHA-256 est conservé ;
- l'identifiant utilisateur réel : il est pseudonymisé avec HMAC-SHA256 et une clé secrète (`AUDIT_HMAC_KEY`) stockée dans le fichier `.env`, jamais commité ;
- l'adresse IP de l'utilisateur.

## 2. Pourquoi ces données sont collectées ?

- **Debug** : retrouver les erreurs, les inputs problématiques et la version concernée.
- **Audit** : reconstituer l'historique complet d'une prédiction à partir de son `request_id` (script `src/audit_query.py`), jusqu'au run MLflow, au commit Git et à la Model Card (`docs/model_card.md`).
- **Conformité réglementaire** : répondre à l'exigence de journalisation automatique de l'AI Act (article 12) pour les systèmes à haut risque.
- **Détection d'incidents et de dérives** : surveiller les performances, la latence et les données reçues (post-market monitoring, article 72 de l'AI Act).

## 3. Base légale

- **Article 6.1.f du RGPD, intérêt légitime** : le logging est nécessaire pour assurer la sécurité, le bon fonctionnement et l'amélioration du service. Les mesures de minimisation et de pseudonymisation garantissent que cet intérêt ne prévaut pas sur les droits des utilisateurs.
- **Article 6.1.c du RGPD, obligation légale** : si le système est classé à haut risque au sens de l'AI Act, la journalisation devient une obligation légale (articles 12 et 19 de l'AI Act).

Les données pseudonymisées restent des données personnelles au sens du RGPD, car elles peuvent être ré-identifiées avec la clé HMAC. Le RGPD reste donc applicable.

## 4. Durée de conservation

Les logs sont conservés **6 mois**, conformément à la durée minimale prévue par l'article 19 de l'AI Act. Cette durée peut être allongée si une réglementation sectorielle l'impose (santé, finance, assurance). À l'issue de cette période, les logs sont supprimés ou anonymisés.

## 5. Droits des utilisateurs

Les utilisateurs conservent leurs droits au titre du RGPD :
- **droit d'accès** : obtenir les logs les concernant ;
- **droit de rectification** : corriger des données inexactes ;
- **droit à l'effacement** : demander la suppression de leurs données.

Pour exercer ces droits, l'identifiant réel de l'utilisateur est pseudonymisé avec la même clé HMAC (ou retrouvé via une table de correspondance stockée séparément et protégée). Cela permet de localiser les entrées associées dans `logs/audit.jsonl`, puis de les communiquer, les corriger ou les supprimer.

## 6. Sécurité et transparence

- La clé HMAC est stockée dans `.env`, exclu du dépôt Git par le `.gitignore`. La valeur par défaut `dev-secret-key` n'est utilisée qu'en développement local.
- L'accès aux logs est réservé aux personnes habilitées (équipe technique, audit, conformité).
- Les utilisateurs sont informés de la collecte des logs, de leur finalité, de leur durée de conservation et de leurs droits dans la politique de confidentialité du service (privacy by design).
