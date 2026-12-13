# DNL mathématiques en espagnol au lycée | Parcours de 90 h

[Consulter le site](https://hadrim-dnl.github.io/mathematiques-espagnol/) · [Dépôt GitHub](https://github.com/hadrim-Dnl/mathematiques-espagnol) · [Licence indiquée sur le site](#licence)

Projet pédagogique bilingue de **DNL mathématiques-espagnol** au lycée, associant mathématiques, communication scientifique en espagnol et cultures hispaniques. Le **parcours prévu** comprend **18 modules et 90 heures**, de la Seconde à la Terminale. La présence d'un module dans la progression ne signifie pas que sa page est déjà publiée.

## Accès rapide

- **Accueil français :** [site en français](https://hadrim-dnl.github.io/mathematiques-espagnol/) (`index.html`).
- **Accueil espagnol :** [site en espagnol](https://hadrim-dnl.github.io/mathematiques-espagnol/index-es.html) (`index-es.html`).
- **Dépôt :** [hadrim-Dnl/mathematiques-espagnol](https://github.com/hadrim-Dnl/mathematiques-espagnol).
- **Plan des pages :** [sitemap.xml](https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml).

## Organisation du parcours

| Niveau | Modules prévus | Volume prévu | Progression principale |
|---|---:|---:|---|
| Seconde | 1 à 6 | 30 h | Observer, représenter, calculer, vérifier et verbaliser. |
| Première | 7 à 12 | 30 h | Formaliser, comparer, conjecturer et argumenter. |
| Terminale | 13 à 18 | 30 h | Modéliser, interpréter, synthétiser et communiquer. |
| **Total** | **18** | **90 h** | **Progression spiralaire sur trois années.** |

Chaque module articule une source ou une situation culturelle, une question mathématique, un modèle ou un calcul, la vérification des résultats et une production en espagnol.

## Pages de Seconde répertoriées dans le sitemap fourni

| Module | Thème | Français | Espagnol |
|---|---|---|---|
| 1 | Mathématiques des civilisations précolombiennes | [FR](seconde-modulo1.html) | [ES](seconde-modulo1-es.html) |
| 2 | Géométrie d'Al-Ándalus et art hispano-musulman | [FR](seconde-modulo2.html) | [ES](seconde-modulo2-es.html) |
| 3 | Commerce hispano-américain et proportionnalité | [FR](seconde-modulo3.html) | [ES](seconde-modulo3-es.html) |
| 4 | Statistiques, démographie et muralisme mexicain | [FR](seconde-modulo4.html) | [ES](seconde-modulo4-es.html) |
| 5 | Fonctions et architecture de Gaudí | [FR](seconde-modulo5.html) | [ES](seconde-modulo5-es.html) |
| 6 | Borges, logique et combinatoire | [FR](seconde-modulo6.html) | [ES](seconde-modulo6-es.html) |

**Première (modules 7 à 12) et Terminale (modules 13 à 18) :** ces modules figurent dans la progression de l'accueil français, mais leurs pages ne figurent pas dans le `sitemap.xml` fourni. L'accueil les signale comme **en préparation**. Ne pas les présenter comme déjà accessibles en français et en espagnol.

## Modules transversaux

Deux parcours complètent les 18 modules numérotés **sans modifier le volume principal de 90 h** :

| Parcours | Français | Espagnol |
|---|---|---|
| Fêtes et traditions hispaniques | [FR](modulo-festividades.html) | [ES](modulo-festividades-es.html) |
| Musique et mathématiques hispaniques | [FR](modulo-musica-hispanica.html) | [ES](modulo-musica-hispanica-es.html) |

## Nommage des fichiers publics

Pour les pages HTML publiques : **minuscules uniquement, sans accents, sans espaces**, avec des tirets entre les mots. La casse des chemins est importante sur GitHub Pages.

- Accueils : `index.html` et `index-es.html`.
- Modules de Seconde : `seconde-modulo1.html` à `seconde-modulo6.html`, avec leurs variantes `-es.html`.
- Modules transversaux : `modulo-festividades.html`, `modulo-festividades-es.html`, `modulo-musica-hispanica.html` et `modulo-musica-hispanica-es.html`.
- Fichiers SEO à la racine : `robots.txt`, `sitemap.xml` et, s'il est utilisé, `llms.txt`.

Lors d'un renommage, mettre à jour **tous les liens entrants**, les balises `canonical`, `hreflang`, `og:url`, les données structurées et le sitemap. Ne pas laisser simultanément d'anciens liens avec majuscules et de nouveaux noms normalisés.

## Sitemap et référencement

Le `sitemap.xml` **fourni avec cette mise à jour** répertorie **18 URL uniques** :

- 2 pages d'accueil (FR/ES) ;
- 12 pages de Seconde (6 modules × 2 langues) ;
- 4 pages transversales (2 parcours × 2 langues).

Chaque entrée comporte les alternatives `hreflang="fr"`, `hreflang="es"` et `hreflang="x-default"`. Les URL de pages utilisent des chemins en minuscules, sans accents ni espaces. **Les fiches pédagogiques ne figurent pas dans ce sitemap fourni** : leur présence dans le dépôt, leur indexabilité et leur éventuelle inclusion future doivent être vérifiées séparément.

L'accueil français fourni déclare comme URL canonique la racine du site : [accueil français](https://hadrim-dnl.github.io/mathematiques-espagnol/). Le sitemap utilise la même adresse pour l'accueil français et `index-es.html` pour l'espagnol.

La présence d'une URL dans un sitemap ne prouve ni son accessibilité effective ni son indexation par Google. Vérifier les réponses HTTP et l'état dans Google Search Console après déploiement.

## Publication sur GitHub Pages

1. Déposer les fichiers corrigés à la racine ou au chemin prévu dans le dépôt.
2. Retirer ou gérer les anciennes versions aux noms non normalisés, après vérification des liens entrants.
3. Enregistrer les modifications (`Commit`) sur la branche de publication.
4. Vérifier la configuration dans **Settings > Pages**, puis le déploiement dans **Actions**.
5. Ouvrir les deux accueils, les pages de modules et le [sitemap](https://hadrim-dnl.github.io/mathematiques-espagnol/sitemap.xml) ; tester les liens et les médias sur mobile et ordinateur.
6. Vérifier l'indexation dans Google Search Console, sans assimiler soumission du sitemap et indexation acquise.

### Test local

À la racine des fichiers du site :

```bash
python -m http.server 8000
```

Ouvrir ensuite `http://localhost:8000/`. Ce test local ne remplace pas la vérification sur GitHub Pages.

## Accessibilité et confidentialité

L'accueil fourni contient notamment un lien d'évitement, une navigation mobile, des styles de focus, des adaptations à la réduction des animations et des textes alternatifs pour plusieurs images. Ces éléments **ne constituent pas une certification RGAA ou WCAG 2.2 AA**. Les tests clavier, zoom, lecteurs d'écran, contrastes et affichages mobiles restent nécessaires sur le site publié.

Les ressources élèves et enseignants doivent être séparées : ne pas publier de corrigés, barèmes confidentiels, données personnelles ou fichiers réservés aux enseignants dans le périmètre public.

## Contribution

- Préserver les contenus pédagogiques, les médias, les fonctionnalités et les liens existants, sauf correction justifiée.
- Vérifier les deux langues et les destinations avant de modifier une URL.
- Tester les pages à différentes largeurs d'écran et au clavier.
- Documenter précisément chaque correction et distinguer les contrôles locaux des tests en ligne.

## Licence

Le pied de page de l'accueil fourni indique **CC BY-NC-SA 4.0** pour le parcours. Voir la [licence Creative Commons BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr). Cette mention ne garantit pas que les photographies, vidéos ou autres contenus de tiers relèvent de cette licence : leurs droits et crédits doivent être contrôlés individuellement.

## Auteur et établissement

**Mohammed Hadri**  
DNL mathématiques en espagnol  
Lycée Pensionnat Sacré-Cœur, Reims

---

*Périmètre de cette mise à jour : vérification documentaire des trois fichiers joints (`README.md`, `index.html`, `sitemap.xml`). Les liens et états du dépôt publié n'ont pas fait l'objet d'un test HTTP exhaustif dans cette révision.*
