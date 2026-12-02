# Checklist d’application du nettoyage CSS

## 0. Préparation
- [ ] Créer une branche Git : `git switch -c nettoyage-css-index`
- [ ] Vérifier que `git status` est propre.
- [ ] Copier `index.html` et `index-ES.html` hors du dépôt comme sauvegarde.
- [ ] Lancer le site localement avec `python -m http.server 8000`.
- [ ] Capturer les deux pages à 320, 375, 768, 1024 et 1440 px.
- [ ] Noter le comportement à 200 % de zoom, au clavier et à l’impression.

## 1. Appliquer le diff prudent
- [ ] Placer `nettoyage-css-index.patch` à la racine du dépôt.
- [ ] Vérifier sans appliquer : `git apply --check nettoyage-css-index.patch`.
- [ ] Appliquer : `git apply nettoyage-css-index.patch`.
- [ ] Contrôler : `git diff -- index.html index-ES.html`.

## 2. Contrôles fonctionnels locaux
- [ ] Ouvrir `http://localhost:8000/`.
- [ ] Ouvrir `http://localhost:8000/index-ES.html`.
- [ ] Vérifier l’image d’en-tête et les images de sections.
- [ ] Vérifier que les titres ne coupent pas les mots arbitrairement.
- [ ] Vérifier que les liens longs restent lisibles.
- [ ] Tester le menu au clavier avec Tab, Entrée, Espace et Échap.
- [ ] Tester 320, 375, 768, 1024 et 1440 px.
- [ ] Tester le zoom à 200 %.
- [ ] Vérifier l’absence de défilement horizontal global.
- [ ] Vérifier les tableaux, le pied de page et l’aperçu avant impression.

## 3. Contrôles techniques
- [ ] Rechercher les règles de séance résiduelles : `grep -n "btn-complete\[data-session\]" index*.html`.
- [ ] Rechercher les coupures globales : `grep -n "overflow-wrap:anywhere" index*.html`.
- [ ] Vérifier qu’il n’existe toujours qu’un `<main>` et un H1 par page.
- [ ] Vérifier canonical, `og:url`, `robots`, `googlebot` et JSON-LD.
- [ ] Vérifier que le JavaScript du menu ne génère aucune erreur dans la console.

## 4. Commit et publication de test
- [ ] Ajouter les fichiers : `git add index.html index-ES.html`.
- [ ] Créer le commit : `git commit -m "Nettoie le CSS des pages d’accueil"`.
- [ ] Pousser la branche : `git push -u origin nettoyage-css-index`.
- [ ] Ouvrir une Pull Request vers la branche publiée.
- [ ] Utiliser le déploiement GitHub Pages de prévisualisation s’il est configuré, sinon tester après fusion contrôlée.

## 5. Contrôle GitHub Pages
- [ ] Attendre la réussite du workflow `pages build and deployment` dans l’onglet Actions.
- [ ] Ouvrir la page française avec un paramètre anti-cache : `?v=css-cleanup-1`.
- [ ] Ouvrir la page espagnole avec le même paramètre.
- [ ] Forcer le rechargement : Ctrl+F5 sous Windows/Linux ou Cmd+Shift+R sous macOS.
- [ ] Refaire les tests aux cinq largeurs et à 200 % de zoom.
- [ ] Vérifier la console et l’onglet Network des DevTools.
- [ ] Vérifier que `index.html` et `index-ES.html` répondent HTTP 200.

## 6. Validation ou retour arrière
- [ ] Si tout est conforme, fusionner la Pull Request.
- [ ] En cas de régression avant commit : `git restore index.html index-ES.html`.
- [ ] En cas de régression après commit non poussé : `git reset --hard HEAD~1`.
- [ ] En cas de régression déjà publiée : `git revert <SHA_DU_COMMIT>` puis pousser.

## Périmètre du patch
Ce patch volontairement prudent :
- supprime le CSS de boutons de séance inutilisé dans les index ;
- corrige les règles d’images qui plaçaient le défilement sur `<img>` ;
- remplace les coupures de mots globales par des règles adaptées aux contenus ;
- retire l’override global `html{overflow-wrap:anywhere}`.

Il ne fusionne pas encore toutes les feuilles CSS et ne modifie pas le JavaScript du menu. Ces opérations doivent former un second lot après validation visuelle du premier.
