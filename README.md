# DNL mathématiques en espagnol au lycée | Parcours 90 h

[![Site GitHub Pages](https://img.shields.io/badge/site-GitHub%20Pages-222?logo=githubpages&logoColor=white)](https://hadrim-dnl.github.io/mathematiques-espagnol/)
[![Dépôt GitHub](https://img.shields.io/badge/dépôt-GitHub-181717?logo=github)](https://github.com/hadrim-Dnl/mathematiques-espagnol)
[![GitHub last commit](https://img.shields.io/github/last-commit/hadrim-Dnl/mathematiques-espagnol)](https://github.com/hadrim-Dnl/mathematiques-espagnol/commits/)
[![GitHub repo size](https://img.shields.io/github/repo-size/hadrim-Dnl/mathematiques-espagnol)](https://github.com/hadrim-Dnl/mathematiques-espagnol)
[![GitHub issues](https://img.shields.io/github/issues/hadrim-Dnl/mathematiques-espagnol)](https://github.com/hadrim-Dnl/mathematiques-espagnol/issues)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)](https://developer.mozilla.org/fr/docs/Web/HTML)
[![Langues](https://img.shields.io/badge/langues-français%20%7C%20español-0b7285)](https://hadrim-dnl.github.io/mathematiques-espagnol/)
[![Sitemap](https://img.shields.io/badge/SEO-sitemap.xml-success)](https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml)
[![robots.txt](https://img.shields.io/badge/SEO-robots.txt-success)](https://hadrim-dnl.github.io/mathematiques-espagnol/robots.txt)

Ce dépôt rassemble des ressources pédagogiques destinées à l'enseignement des **mathématiques en espagnol au lycée**, dans le cadre de la **DNL (discipline non linguistique)**. Le site propose un parcours bilingue français-espagnol organisé pour accompagner les apprentissages mathématiques, linguistiques et culturels.

## Accès au projet

- **Site publié :** [hadrim-dnl.github.io/mathematiques-espagnol/](https://hadrim-dnl.github.io/mathematiques-espagnol/)
- **Dépôt source :** [github.com/hadrim-Dnl/mathematiques-espagnol](https://github.com/hadrim-Dnl/mathematiques-espagnol)
- **Plan du site :** [sitemap.xml](https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml)
- **Directives d'exploration :** [robots.txt](https://hadrim-dnl.github.io/mathematiques-espagnol/robots.txt)

## Objectifs pédagogiques

- enseigner des notions mathématiques en langue espagnole ;
- développer le vocabulaire scientifique et la prise de parole en espagnol ;
- proposer des ressources adaptées aux élèves de lycée ;
- relier les mathématiques aux cultures, à l'histoire et au patrimoine des mondes hispaniques ;
- mettre à disposition des supports numériques accessibles depuis un navigateur.

## Contenus

Le projet comprend notamment :

- des séquences et activités de mathématiques en espagnol ;
- des fiches de cours, des fiches de travail et des corrigés ;
- des modules bilingues en français et en espagnol ;
- des ressources culturelles consacrées aux mondes hispaniques ;
- des activités orales et des tâches finales ;
- un parcours structuré pour le niveau lycée.

## Installation

Ce projet est un site web statique. Il ne nécessite ni base de données, ni gestionnaire de paquets, ni compilation.

### Prérequis

- un navigateur récent, par exemple Firefox, Chrome, Edge ou Safari ;
- **Git** pour cloner et mettre à jour le dépôt ;
- facultativement **Python 3** pour lancer un serveur HTTP local.

### Option 1 : téléchargement direct

1. Ouvrir le [dépôt GitHub](https://github.com/hadrim-Dnl/mathematiques-espagnol).
2. Sélectionner **Code**, puis **Download ZIP**.
3. Extraire entièrement l'archive.
4. Ouvrir `index.html` dans un navigateur.

Cette méthode convient pour une simple consultation. Certaines fonctions liées aux chemins, aux modules ou aux requêtes HTTP peuvent toutefois nécessiter un serveur local.

### Option 2 : clonage avec Git

```bash
git clone https://github.com/hadrim-Dnl/mathematiques-espagnol.git
cd mathematiques-espagnol
```

Pour récupérer ensuite les dernières modifications :

```bash
git pull origin main
```

> Si la branche principale porte un autre nom que `main`, remplacez `main` par son nom réel.

### Lancer un serveur local

Depuis la racine du projet :

```bash
python -m http.server 8000
```

Sous certains systèmes, la commande peut être :

```bash
python3 -m http.server 8000
```

Ouvrir ensuite :

```text
http://localhost:8000/
```

Pour arrêter le serveur, utiliser `Ctrl+C` dans le terminal.

## Publication avec GitHub Pages

Le site est publié depuis ce dépôt avec **GitHub Pages**.

Pour vérifier ou modifier sa configuration :

1. ouvrir les **Settings** du dépôt ;
2. sélectionner **Pages** ;
3. vérifier la source de publication dans **Build and deployment** ;
4. sélectionner la branche et le dossier contenant le site, si nécessaire ;
5. enregistrer, puis attendre la fin du déploiement.

Le site public est disponible à l'adresse :

```text
https://hadrim-dnl.github.io/mathematiques-espagnol/
```

## Référencement et indexation

Le dépôt contient les fichiers techniques suivants :

- `sitemap.xml`, qui répertorie les pages destinées à être explorées ;
- `robots.txt`, qui autorise l'exploration du site et indique l'adresse du sitemap.

Les pages doivent conserver :

- des titres uniques et descriptifs ;
- une balise `meta description` pertinente ;
- une URL canonique correspondant exactement à l'URL publiée ;
- des liens internes accessibles et explorables ;
- un attribut `lang` cohérent avec la langue principale ;
- des liens `hreflang` adaptés lorsque des versions française et espagnole se correspondent.

Après l'ajout, la suppression ou le renommage d'une page publique, mettre à jour `sitemap.xml` et vérifier que l'URL renvoie bien un code HTTP `200` avant de demander une nouvelle exploration dans Google Search Console.

## Accessibilité et qualité web

Les ressources visent une consultation confortable sur ordinateur, tablette et téléphone. Les contributions doivent autant que possible respecter :

- un HTML5 sémantique ;
- une navigation utilisable au clavier ;
- des textes alternatifs pour les images informatives ;
- un contraste suffisant ;
- une mise en page responsive sans débordement horizontal ;
- les recommandations **WCAG 2.2 niveau AA**.

## Contribuer

1. Créer une branche dédiée :

   ```bash
   git switch -c amelioration/nom-de-la-modification
   ```

2. Effectuer et tester les modifications.
3. Enregistrer les changements :

   ```bash
   git add .
   git commit -m "Décrire clairement la modification"
   git push -u origin amelioration/nom-de-la-modification
   ```

4. Ouvrir une *pull request* depuis GitHub.

Pour signaler une erreur pédagogique, linguistique ou technique, ouvrir une [issue](https://github.com/hadrim-Dnl/mathematiques-espagnol/issues).

## Auteur

**Mohammed HADRI**  
Projet pédagogique de DNL mathématiques-espagnol au lycée.

## Licence

Sauf mention contraire dans le dépôt ou dans une ressource, les conditions de réutilisation restent à préciser. Avant toute redistribution, vérifier la licence associée aux textes, images, médias et documents utilisés.
