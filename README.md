# DNL mathématiques en espagnol au lycée | Parcours 90 h

[![Consulter le site](https://img.shields.io/badge/GitHub%20Pages-consulter-2ea44f?logo=github)](https://hadrim-dnl.github.io/mathematiques-espagnol/)
[![Langues](https://img.shields.io/badge/langues-fran%C3%A7ais%20%7C%20espagnol-173f5f)](https://hadrim-dnl.github.io/mathematiques-espagnol/)
[![Licence indiquée sur le site](https://img.shields.io/badge/contenus-CC%20BY--NC--SA%204.0-a63c27)](#licence)

Site pédagogique bilingue consacré à la **DNL mathématiques en espagnol au lycée**. Le parcours présente **18 modules sur 90 heures**, répartis de la Seconde à la Terminale, et associe mathématiques, espagnol scientifique et cultures des mondes hispaniques.

## Accès rapide

- **Site publié :** [DNL mathématiques en espagnol au lycée | Parcours 90 h](https://hadrim-dnl.github.io/mathematiques-espagnol/)
- **Dépôt GitHub :** [hadrim-Dnl/mathematiques-espagnol](https://github.com/hadrim-Dnl/mathematiques-espagnol)
- **Accueil en français :** [`index.html`](https://hadrim-dnl.github.io/mathematiques-espagnol/)
- **Accueil en espagnol :** [`index-ES.html`](https://hadrim-dnl.github.io/mathematiques-espagnol/index-ES.html)

## Organisation du parcours

| Niveau | Modules | Durée | Progression principale |
|---|---:|---:|---|
| Seconde | 1 à 6 | 30 h | Observer, représenter, calculer et verbaliser |
| Première | 7 à 12 | 30 h | Formaliser, comparer, conjecturer et argumenter |
| Terminale | 13 à 18 | 30 h | Modéliser, interpréter, synthétiser et communiquer |
| **Total** | **18 modules** | **90 h** | Progression spiralaire sur les trois années |

Chaque module articule :

- une situation ou une source culturelle hispanique ;
- une question mathématique ;
- un modèle, un calcul ou une démonstration ;
- une vérification des résultats ;
- une production ou une médiation en espagnol.

## Thématiques

Le parcours aborde notamment :

- les civilisations précolombiennes, les numérations et les représentations ;
- la géométrie d’Al-Ándalus, les symétries et les pavages ;
- la proportionnalité, les pourcentages et le commerce hispano-américain ;
- les statistiques, la démographie et le muralisme mexicain ;
- l’architecture de Gaudí, les fonctions et la géométrie de l’espace ;
- Borges, la logique et la combinatoire ;
- les suites, les probabilités, les fractales et les humanités numériques ;
- les mathématiques musicales, l’art numérique et le réalisme magique.

Deux parcours transversaux complètent les 18 modules numérotés :

- fêtes et traditions hispaniques ;
- musique et mathématiques hispaniques.

## Versions française et espagnole

Les deux pages d’accueil sont :

- `index.html` pour la version française ;
- `index-ES.html` pour la version espagnole.

Elles comportent des adresses canoniques et des liens `hreflang` vers les versions française, espagnole et `x-default`.

## Fichiers vérifiés pour ce README

```text
.
├── README.md
├── index.html
├── index-ES.html
├── google2aabbef0ae16feae.html
├── robots.txt
└── sitemap.xml
```

Cette liste correspond uniquement aux fichiers examinés lors de la rédaction et du contrôle du présent README. Elle ne constitue pas l’inventaire complet du dépôt.

## Vérification et indexation

Le fichier `google2aabbef0ae16feae.html` est un fichier de validation de propriété pour Google. Il doit rester à la racine du site pour que la validation associée puisse fonctionner.

Les deux pages d’accueil examinées comprennent notamment :

- une balise `canonical` ;
- des liens `hreflang` en français et en espagnol, ainsi qu’un lien `x-default` ;
- des métadonnées Open Graph et Twitter Cards ;
- des données structurées Schema.org ;
- une référence à `sitemap.xml`.

Le fichier `robots.txt` autorise l’exploration du site et déclare l’adresse du sitemap.

Le `sitemap.xml` fourni contient les deux pages d’accueil, les pages françaises et espagnoles des modules 1 à 6, les deux modules transversaux et de nombreuses fiches pédagogiques. Sa cohérence avec tous les liens des accueils n’est cependant pas complète au moment du contrôle.

## État des liens vers les modules

- Sur la page française, les liens des modules 1 à 6 correspondent aux pages de modules répertoriées dans le sitemap.
- Sur la page espagnole, les liens des modules 2 à 6 correspondent aux pages espagnoles répertoriées dans le sitemap.
- Le lien espagnol du module 1 utilise `Seconde-Modulo1-ES-lie-100.html`, tandis que le sitemap répertorie `seconde-modulo1-es.html`. Cette différence de nom et de casse doit être corrigée ou justifiée.
- Les pages d’accueil utilisent `Premiere-Modulo7.html` à `Premiere-Modulo12.html` et `Terminale-Modulo13.html` à `Terminale-Modulo18.html`. Ces pages de modules ne figurent pas dans le sitemap fourni.
- Sur la page espagnole, les modules 7 à 18 pointent vers les mêmes fichiers que la page française. Leur contenu réellement espagnol ou bilingue doit être vérifié avant de présenter l’ensemble des 18 modules comme entièrement disponible dans les deux langues.
- Les liens des modules transversaux français et espagnols correspondent aux entrées présentes dans le sitemap.

> Le README décrit donc un site avec deux accueils linguistiques. Il ne garantit pas que chacun des 18 modules possède déjà une page distincte en français et en espagnol.

## Publication avec GitHub Pages

Le projet est publié à l’adresse suivante :

[https://hadrim-dnl.github.io/mathematiques-espagnol/](https://hadrim-dnl.github.io/mathematiques-espagnol/)

Après chaque modification :

1. envoyer les fichiers modifiés dans le dépôt ;
2. attendre la fin du déploiement GitHub Pages ;
3. vérifier les pages française et espagnole ;
4. contrôler les liens, les images et l’affichage sur mobile et sur ordinateur.

La branche et le dossier de publication doivent être vérifiés dans **Settings > Pages** du dépôt, car ils ne sont pas établis par les fichiers examinés.

## Test local

Pour tester le site avec un serveur local Python :

```bash
python -m http.server 8000
```

Ouvrir ensuite :

```text
http://localhost:8000/
```

## Accessibilité

Les pages examinées intègrent plusieurs dispositifs d’accessibilité et d’adaptation :

- lien d’évitement vers le contenu principal ;
- navigation au clavier et indicateurs de focus visibles ;
- menu adapté aux petits écrans ;
- zones interactives d’au moins 44 px dans les styles concernés ;
- prise en compte de `prefers-reduced-motion` ;
- styles d’impression ;
- textes alternatifs pour les images informatives.

Ces éléments ne constituent pas, à eux seuls, une déclaration de conformité complète au RGAA ou aux WCAG. Une validation complète nécessite des tests automatiques et manuels sur l’ensemble des pages.

## Contribution

Avant toute contribution :

1. préserver les contenus pédagogiques, les liens, les médias et les fonctionnalités existantes ;
2. respecter la casse exacte des noms de fichiers, importante sur GitHub Pages ;
3. contrôler les versions française et espagnole lorsqu’un lien bilingue est modifié ;
4. tester l’affichage sur mobile et sur ordinateur ;
5. ne publier aucune donnée personnelle ni ressource enseignante confidentielle ;
6. décrire clairement les fichiers et les changements proposés.

## Licence

Les pieds de page des versions française et espagnole indiquent la licence **CC BY-NC-SA 4.0** pour le parcours.

Consulter le [résumé officiel de la licence CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr).

Cette indication ne permet pas de conclure automatiquement que tous les médias ou contenus provenant de tiers sont couverts par la même licence. Leurs crédits et conditions d’utilisation doivent être vérifiés séparément.

## Auteur et établissement

**Mohammed Hadri**  
DNL mathématiques en espagnol  
Lycée Pensionnat Sacré-Cœur, Reims
