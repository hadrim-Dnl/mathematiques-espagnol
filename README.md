# DNL mathématiques en espagnol au lycée | Parcours 90 h

[Consulter le site](https://hadrim-dnl.github.io/mathematiques-espagnol/) · [Version espagnole](https://hadrim-dnl.github.io/mathematiques-espagnol/index-ES.html) · [Dépôt GitHub](https://github.com/hadrim-Dnl/mathematiques-espagnol) · [Sitemap](https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml) · [robots.txt](https://hadrim-dnl.github.io/mathematiques-espagnol/robots.txt)

## Présentation

Ressources pédagogiques bilingues français-espagnol pour l’enseignement des mathématiques en DNL au lycée. Le parcours articule **18 modules sur 90 heures**, de la Seconde à la Terminale, ainsi que deux modules transversaux consacrés aux festivités et aux musiques des mondes hispaniques.

La progression suit une chaîne didactique commune :

> source culturelle → question mathématique → modèle → vérification → verbalisation en espagnol → trace réutilisable

Les contextes culturels ne sont pas décoratifs : ils servent de sources, de situations-problèmes et de supports de communication scientifique.

## Structure du parcours

| Niveau | Modules | Durée | Dominantes |
|---|---:|---:|---|
| Seconde | 1 à 6 | 30 h | Numération, géométrie, proportionnalité, statistiques, fonctions, logique et combinatoire |
| Première | 7 à 12 | 30 h | Géométrie 3D, second degré, suites, probabilités, itérations et poésie mathématique |
| Terminale | 13 à 18 | 30 h | Modélisation, humanités numériques, statistiques, musique, art conceptuel et réalisme magique |

### Modules de Seconde

1. **Mathématiques des civilisations précolombiennes** : quipus, numération maya et géométrie nazca.
2. **Géométrie d’Al-Ándalus** : pavages, symétries, transformations et patrimoine mudéjar.
3. **Commerce hispano-américain** : Potosí, proportionnalité, pourcentages et inflation.
4. **Statistiques et muralisme mexicain** : données fiables, moyenne, médiane, quartiles et graphiques.
5. **Gaudí, fonctions et architecture** : fonction affine, parabole, chaînette, croissance et échelle.
6. **Borges, logique et combinatoire** : puissances, fini et infini, graphes narratifs et littérature sous contrainte.

### Modules transversaux

- **Festivités hispaniques et mathématiques** : Día de Muertos, Noël, Rois mages, Semaine sainte, symétries, proportions et probabilités.
- **Musique hispanique et mathématiques** : zampoña, cycles flamencos, rythmes caribéens, fréquences, battements, spectrogrammes et synthèse sonore.

## Champs disciplinaires | Ámbitos disciplinares

Le parcours mobilise sept ensembles complémentaires :

- **Mathématiques / Matemáticas** : numération, calcul algébrique, équations, inéquations, proportionnalité, géométrie plane et spatiale, transformations, trigonométrie, fonctions, second degré, dérivation, suites, probabilités, statistiques, logique, combinatoire et modélisation.
- **Espagnol scientifique / Español científico** : lexique bilingue, description, justification, argumentation, médiation, interaction et présentation orale, avec une progression CECRL/MCER A2 → B1 → B2.
- **Histoire, géographie et patrimoine / Historia, geografía y patrimonio** : civilisations précolombiennes, Al-Ándalus, Potosí, routes commerciales, démographie, urbanisme latino-américain, fêtes et traditions.
- **Arts et architecture / Artes y arquitectura** : Alhambra, art mudéjar, Antoni Gaudí, muralisme mexicain, art cinétique latino-américain, art numérique, fractales et art conceptuel.
- **Littérature et humanités / Literatura y humanidades** : Jorge Luis Borges, Octavio Paz, labyrinthes, infini, poésie, réalisme magique, narration et lecture critique.
- **Musique, sciences et numérique / Música, ciencias y tecnología digital** : rythme, proportions, périodicité, fonctions, signaux, algorithmique, simulations, stylométrie, corpus et humanités numériques.
- **Sciences sociales et économiques / Ciencias sociales y económicas** : commerce, monnaies, pourcentages, inflation, indicateurs démographiques, représentation des données, corrélation et causalité.

## Organisation des fichiers

```text
.
├── index.html
├── index-ES.html
├── Seconde-Modulo1.html … Seconde-Modulo6.html
├── Seconde-Modulo1-ES-lie-100.html
├── Seconde-Modulo2-ES-avec-lien-FR.html … Seconde-Modulo6-ES-avec-lien-FR.html
├── Premiere-Modulo7.html … Premiere-Modulo12.html
├── Terminale-Modulo13.html … Terminale-Modulo18.html
├── Modulo-Festividades.html
├── Modulo-Festividades-ES-avec-lien-FR.html
├── Modulo-Musica-Hispanica.html
├── Modulo-Musica-Hispanica-ES-avec-lien-FR.html
├── sitemap.xml
├── robots.txt
└── README.md
```

Les noms exacts des pages espagnoles de Première et Terminale doivent rester cohérents avec les liens réellement publiés dans `index-ES.html`.

## Référencement technique

Le site utilise :

- une URL canonique autoréférente sur chaque page indexable ;
- `hreflang="fr"`, `hreflang="es"` et `hreflang="x-default"` pour les paires linguistiques ;
- des titres et descriptions propres à chaque ressource ;
- les directives `robots` et `googlebot` en `index, follow` ;
- Open Graph et Twitter Cards ;
- des données structurées Schema.org de type `WebSite`, `WebPage`, `Course`, `BreadcrumbList`, `FAQPage` ou `EducationalOrganization` selon les pages ;
- un maillage interne descriptif entre l’accueil, les modules et les versions linguistiques ;
- [sitemap.xml](https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml) et [robots.txt](https://hadrim-dnl.github.io/mathematiques-espagnol/robots.txt).

> La balise `meta keywords` n’est pas utilisée par Google pour le classement. Les priorités sont le contenu utile, les titres et descriptions uniques, le maillage interne, les canoniques, les données structurées valides et les performances mobiles.

### Maintenance SEO et maillage interne

Après l’ajout, la suppression ou le renommage d’une page :

1. mettre à jour `sitemap.xml` ;
2. vérifier que la page renvoie HTTP 200 ;
3. vérifier que la canonical correspond exactement à l’URL publiée ;
4. vérifier que `og:url` est identique à la canonical ;
5. contrôler les réciproques `hreflang` françaises et espagnoles ;
6. maintenir les liens précédent, accueil et suivant dans chaque séquence ;
7. ne renseigner `lastmod` dans le sitemap qu’après une modification réelle ;
8. tester les URL prioritaires dans Google Search Console avec **Inspection de l’URL** ;
9. soumettre `https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml`.

## Accessibilité et qualité

Le projet vise la conformité **WCAG 2.2 niveau AA** :

- HTML5 sémantique avec un seul `<main>` et un seul H1 par page ;
- navigation complète au clavier et focus visible ;
- zones tactiles d’environ 44 × 44 px ;
- textes alternatifs pertinents et titres d’iframes ;
- mise en page responsive à partir de 320 px ;
- reflow à 200 % sans perte de contenu ;
- prise en charge de `prefers-reduced-motion` ;
- styles d’impression ;
- tableaux adaptatifs et médias fluides.

## Installation locale

```bash
git clone https://github.com/hadrim-Dnl/mathematiques-espagnol.git
cd mathematiques-espagnol
python -m http.server 8000
```

Ouvrir ensuite `http://localhost:8000/`.

## Publication avec GitHub Pages

Dans le dépôt GitHub : **Settings → Pages → Build and deployment**, sélectionner la branche de publication et le dossier contenant `index.html`, puis attendre la fin du déploiement.

## Contrôles recommandés avant publication

- validation HTML avec le validateur du W3C ;
- contrôle CSS et responsive à 320, 375, 768, 1024 et 1440 px ;
- audit clavier, focus, contraste et zoom à 200 % ;
- validation JSON-LD avec Rich Results Test ou Schema.org Validator ;
- vérification des liens internes et des ressources distantes ;
- test des canonical, `hreflang`, `sitemap.xml` et `robots.txt` ;
- audit Lighthouse mobile après déploiement.

## Auteur

Mohammed HADRI, projet pédagogique de DNL mathématiques-espagnol au lycée.

## Licence

Les pages de cours indiquent une diffusion sous **CC BY-NC-SA 4.0**. Les licences des images, vidéos, médias et documents tiers doivent toutefois être vérifiées individuellement avant redistribution.
