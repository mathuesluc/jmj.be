# jmj.be

Site JMJ Belgique 2027 (Church4You). Chaque modification poussée sur la branche `main` est publiée automatiquement sur https://www.jmj.be par l'hébergement OVH (déploiement Git, dossier `www`).

- `index.html` : tout le site (pages, styles, scripts).
- `assets/` : images.
- `.htaccess` : renvoi de jmj.be vers https://www.jmj.be et des anciennes pages vers l'accueil.
- `googleb9dc4aba9445a971.html` : vérification Google Search Console, ne pas supprimer.

## Une page par rubrique (référencement)

`index.html` est la page d'accueil et le modèle de tout le site. Les dossiers `seoul/`, `beauraing/`, `les-jmj/`, `infos/`, `jeux/` et `contact/` sont générés à partir d'elle par `python3 build.py`, qui leur donne leur titre, leur description et leur adresse canonique, et met à jour `sitemap.xml`.

**Après toute modification de `index.html`, relancer `python3 build.py` avant de publier.**
