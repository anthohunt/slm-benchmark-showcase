# Revue 02/12/2026 : slm-benchmark-showcase, bilan

- Branche : https://github.com/anthohunt/slm-benchmark-showcase/tree/revue-0212 (rien n'a été fusionné dans `main`)
- Run CI vert : https://github.com/anthohunt/slm-benchmark-showcase/actions/runs/46908166773 (vérifications, 5 tests pytest, liens externes vérifiés par lychee)
- Audit complet : [audit-0212.md](audit-0212.md)

## Ce qui a changé sur la branche

1. README EN et FR restructurés : statut et caractère privé annoncés dès le début, sigle SLM défini, sections Fonctions / Méthode / Architecture / Déploiement / Limites / Pile.
2. `.claude/settings.json` n'est plus suivi par git ; un `.gitignore` est ajouté.
3. `scripts/check_showcase.py` et `tests/test_showcase.py` vérifient : liens locaux, mêmes visuels en EN et FR, WebP valides et de moins de 500 Ko, SVG valides avec `<title>`, et aucune donnée privée dans les fichiers suivis (e-mail, IP, chemin local, nom de constructeur interdit, domaine de l'école, clé).
4. Workflow `.github/workflows/checks.yml` avec un badge dans les README.

## Critiques de l'audit

| # | Gravité | Critique | Statut |
|---|---|---|---|
| C1 | Haute | `.claude/settings.json` publié | **Fait** : retiré du suivi et ignoré. Reste dans le commit 7f5ece7 de `revue-0212` → **à valider par Anthony** (supprimer la branche après la revue, voir C16) |
| C2 | Haute | E-mail de l'école dans 8 commits de `main` | **À valider par Anthony** : demande une réécriture de l'historique de `main`, que je n'ai pas le droit de faire (geste plus bas) |
| C3 | Haute | Anciens liens Drive dans l'historique | **À valider par Anthony** : passer les 3 vidéos Drive en privé (geste Drive) et les purger de l'historique en même temps que C2 |
| C4 | Haute | Aucun résultat chiffré | **Non fait** : aucun score n'est prouvé dans le dépôt, et les latences de la première version datent de l'époque CPU. Section « Limits » ajoutée pour le dire. Pour corriger, il faut un export daté des scores, avec l'accord de l'école |
| C5 | Haute | « Questions et résultats privés » alors que l'aperçu en montre | **Fait** côté texte : le README dit que l'aperçu montre quelques intitulés et scores. **À valider par Anthony** : accord de l'école sur ces extraits |
| C6 | Haute | But affiché, mais le petit modèle visé ne tourne plus | **Fait** : encadré « Status » en tête |
| C7 | Moyenne | Mention « code privé » reléguée à la dernière ligne | **Fait** : encadré en tête |
| C8 | Moyenne | Légende qui promet rejeu et comparaison | **Fait** : la légende décrit ce qu'on voit vraiment |
| C9 | Moyenne | Aperçu illisible à 800 px | **Non fait** : il n'existe aucune capture plus grande, ni dans le dépôt ni sur ingevision.cloud/img/banc-slm/. Il faudrait recapturer le banc (VPN de l'école) |
| C10 | Moyenne | README FR qui affiche d'abord les visuels EN | **Fait** |
| C11 | Moyenne | Démo FR à moitié traduite | **Fait** : la légende précise que les questions restent en anglais |
| C12 | Moyenne | Franglais (run/série, LLM-juge, prompt) | **Fait** : « série », « juge LLM », « consigne » partout |
| C13 | Moyenne | Rien de vérifiable (exemples, schéma, règles) | **Non fait** : il faudrait le vrai schéma et des questions tirées du code privé, et je refuse de les inventer. **À valider par Anthony** : exporter 1 question par famille et le schéma Pydantic |
| C14 | Moyenne | Pas de licence | **À valider par Anthony** : le choix de la licence lui revient (proposition : CC BY 4.0 pour les textes et images) |
| C15 | Moyenne | Protocole incomplet | **Fait en partie** : la liste du matériel visé est rétablie (elle vient de ca50f8d). **Non fait** : tags Ollama, température, graine, qui ne sont prouvés nulle part |
| C16 | Moyenne | Branches `refonte` et `revue-0212` publiques | **À valider par Anthony** : supprimer `refonte` maintenant, et `revue-0212` une fois la branche fusionnée ou abandonnée |
| C17 | Moyenne | Traces d'outillage dans les messages de commit | **À valider par Anthony** : à nettoyer pendant la réécriture C2/C3. Les commits de cette revue portent encore les lignes d'attribution imposées par la session |
| C18 | Basse | Ni CI ni vérification des liens | **Fait** : workflow vert + badge |
| C19 | Basse | Message de commit 46e65d3 inexact | **Non fait** : il faudrait réécrire l'historique de `main` |
| C20 | Basse | Anciens GIF qui alourdissent l'historique (8,7 Mo) | **À valider par Anthony** : purge pendant la réécriture C2/C3 |
| C21 | Basse | Messages FR/EN mélangés, deux identités | **Fait** pour les nouveaux commits (anglais). L'ancien historique reste **à valider** (`.mailmap` ou réécriture) |
| C22 | Basse | Description et topics ; SLM non défini | SLM : **fait**. Description et topics : **à valider par Anthony** (propositions plus bas) |
| C23 | Basse | Plan peu clair (« Using it », « Deployment ») | **Fait** |
| C24 | Basse | Diagramme : fond blanc, police de 12 px | **Non fait** : refaire la mise en page du SVG risquait de casser le schéma relu par Anthony ; sur fond sombre, le fond blanc reste lisible comme une carte |
| C25 | Basse | Dates CPU/GPU ambiguës ; « running continuously » | **Fait** : « no public demo », dates reformulées |
| C26 | Basse | Légendes superposées sur la page ingevision | **À valider par Anthony** : service en ligne (geste plus bas) |
| C27 | Basse | Ni issues, ni releases, ni tags | **À valider par Anthony** (réglages GitHub plus bas) |
| C28 | Basse | Manques face aux dépôts de référence | **Fait en partie** : badge CI, sections Méthode et Limites. Tableau de résultats et licence : voir C4 et C14 |

## Réglages GitHub proposés (non appliqués)

- **Description** : `Bench for small language models: 28 questions, fixed-rule scoring, no LLM judge. Showcase, code private.`
- **Topics** : garder `benchmark, gemma, llm-benchmark, llm-evaluation, ollama, showcase, small-language-models` et ajouter `rag, structured-output, pydantic-ai, threejs`.
- **Site** : `https://ingevision.cloud/?lang=en&p=banc-slm`
- Activer les **Issues** (ou Discussions) ; après fusion, créer le tag `v1.0-showcase`.
- Ajouter un fichier **LICENSE**, une fois la licence choisie (C14).

## Gestes à faire par Anthony

1. **Fusion** : relire `revue-0212`, puis la fusionner dans `main` par une pull request. Au passage, `.claude/settings.json` ne doit pas arriver dans `main` : c'est le cas, puisqu'il est retiré dans la branche.
2. **Drive (C3)** : passer en privé, ou supprimer, les 3 vidéos dont les liens figuraient dans le README avant b48f647.
3. **Historique (C2, C3, C17, C20)**, si tu acceptes de réécrire `main`, sur un clone neuf :
   `git filter-repo --mailmap mailmap.txt --replace-text drive-ids.txt --strip-blobs-bigger-than 1M --message-callback '<retirer les lignes Claude-Session et Co-Authored-By>'`
   puis `git push --force --all`. Prévenir avant : toutes les empreintes de commit changent, et le run CI ci-dessus ne pointera plus sur le bon commit.
4. **Branches (C16)** : supprimer `refonte` ; supprimer `revue-0212` après fusion.
5. **École (C5, C13, C4)** : obtenir l'accord sur les extraits visibles dans l'aperçu, et, si possible, sur un export de quelques questions et des scores agrégés.
6. **ingevision.cloud (C26)** : sur la page banc-slm, n'afficher qu'une légende animée à la fois. Le texte du site reprend le README : le resynchroniser après la fusion (encadré Status, « no public demo »).
7. **LinkedIn et le profil GitHub** : l'outil de liens les exclut ou ne peut pas les joindre d'ici. Les ouvrir une fois à la main.
