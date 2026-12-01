# DNL mathématiques en espagnol au lycée | Parcours 90 h

[Consulter le site](https://hadrim-dnl.github.io/mathematiques-espagnol/) · [Dépôt GitHub](https://github.com/hadrim-Dnl/mathematiques-espagnol) · [Sitemap](https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml) · [robots.txt](https://hadrim-dnl.github.io/robots.txt)

## Présentation

Ressources pédagogiques bilingues français-espagnol pour l'enseignement des mathématiques en DNL au lycée. Le parcours de 90 heures relie notions mathématiques, langue scientifique et cultures des mondes hispaniques, de la Seconde à la Terminale.

## Contenus

- modules de cours et activités en français et en espagnol ;
- fiches élèves, supports de travail et tâches finales ;
- numération précolombienne, géométrie de l'Alhambra, Potosí et inflation, statistiques et muralisme, Gaudí, Borges, musique et festivités hispaniques ;
- pages bilingues reliées par `hreflang`.

## Champs disciplinaires | Ámbitos disciplinares

Le parcours mobilise **sept ensembles disciplinaires complémentaires** :

1. **Mathématiques / Matemáticas** : numération, calcul algébrique, équations, inéquations, proportionnalité, géométrie plane et spatiale, transformations, trigonométrie, fonctions, second degré, dérivation, suites, probabilités, statistiques, logique, combinatoire et modélisation.
2. **Espagnol scientifique / Español científico** : lexique bilingue, description, justification, argumentation, médiation, interaction et présentation orale, avec une progression CECRL/MCER A2 → B1 → B2.
3. **Histoire, géographie et patrimoine / Historia, geografía y patrimonio** : civilisations précolombiennes, Al-Ándalus, Potosí, routes commerciales, démographie, urbanisme latino-américain, fêtes et traditions.
4. **Arts et architecture / Artes y arquitectura** : Alhambra, art mudéjar, Antoni Gaudí, muralisme mexicain, art cinétique latino-américain, art numérique, fractales et art conceptuel.
5. **Littérature et humanités / Literatura y humanidades** : Jorge Luis Borges, Octavio Paz, labyrinthes, infini, poésie, réalisme magique, narration et lecture critique.
6. **Musique, sciences et numérique / Música, ciencias y tecnología digital** : rythme, proportions, périodicité, fonctions, signaux, algorithmique, simulations, stylométrie, corpus et humanités numériques.
7. **Sciences sociales et économiques / Ciencias sociales y económicas** : commerce, monnaies, pourcentages, inflation, indicateurs démographiques, représentation des données, corrélation et causalité.

> Les contextes culturels ne sont pas décoratifs : ils servent de sources, de situations-problèmes et de supports de communication scientifique.  
> Los contextos culturales no son decorativos: funcionan como fuentes, situaciones problemáticas y soportes de comunicación científica.

## Référencement technique

Le site utilise :

- une URL canonique autoréférente sur chaque page ;
- `hreflang="fr"`, `hreflang="es"` et `hreflang="x-default"` pour les paires linguistiques ;
- des titres et descriptions propres à chaque ressource ;
- Open Graph et Twitter Cards ;
- des données structurées Schema.org de type `WebSite`, `WebPage`, `Course`, `BreadcrumbList` ou `EducationalOrganization` selon les pages ;
- [`sitemap.xml`](https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml) et [`robots.txt`](https://hadrim-dnl.github.io/robots.txt).

Après ajout, suppression ou renommage d'une page :

1. mettre à jour `sitemap.xml` ;
2. vérifier que la page renvoie HTTP 200 ;
3. vérifier que la canonical correspond exactement à l'URL publiée ;
4. contrôler les réciproques `hreflang` ;
5. tester la page dans Google Search Console avec **Inspection de l'URL** ;
6. soumettre `https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml`.

> `meta keywords` n'est pas utilisée par Google pour le classement. Les priorités restent le contenu utile, les titres et descriptions uniques, le maillage interne, les canoniques, les données structurées valides et les performances mobile.

## Installation locale

```bash
git clone https://github.com/hadrim-Dnl/mathematiques-espagnol.git
cd mathematiques-espagnol
python -m http.server 8000
```

Ouvrir ensuite `http://localhost:8000/`.

## Publication avec GitHub Pages

Dans le dépôt GitHub : **Settings → Pages → Build and deployment**, sélectionner la branche de publication et le dossier contenant `index.html`, puis attendre la fin du déploiement.

## Qualité et accessibilité

Le projet vise HTML5 sémantique, navigation clavier, textes alternatifs pertinents, affichage responsive et conformité WCAG 2.2 AA.

## Auteur

Mohammed HADRI, projet pédagogique de DNL mathématiques-espagnol au lycée.

## Licence

Les conditions de réutilisation restent à préciser. Les licences des textes, images, médias et documents tiers doivent être vérifiées avant redistribution.


### Maintenance SEO et maillage interne

- Conserver une canonical autoréférente et une `og:url` identique sur chaque page.
- Vérifier les paires `hreflang` françaises et espagnoles après chaque renommage.
- Maintenir les liens précédent/accueil/suivant entre les six modules de Seconde.
- Régénérer `sitemap.xml` après ajout ou suppression et ne dater `lastmod` qu’après une modification réelle.
- Tester les URL prioritaires dans Google Search Console après publication.
