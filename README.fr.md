[English](README.md) · **Français**

# Banc d'évaluation de petits modèles

[![checks](https://github.com/anthohunt/slm-benchmark-showcase/actions/workflows/checks.yml/badge.svg)](https://github.com/anthohunt/slm-benchmark-showcase/actions/workflows/checks.yml)

**Les mêmes 28 questions pour chaque petit modèle de langage (SLM), notées par des règles fixes, sans juge humain ni juge LLM.** Construit pour choisir le modèle d'un agent qui tourne sur un casque de réalité virtuelle ou un téléphone.

> **Dépôt vitrine.** Le code, le jeu complet de questions et les résultats sont privés, dans le dépôt de l'école. Cette page décrit le banc ; l'aperçu ci-dessous montre quelques intitulés de questions et scores de séries enregistrées.
>
> **État.** Construit pour un stage d'été 2026 : 146 séries enregistrées du 1er au 10 août 2026. Depuis le 16 novembre 2026, seul Gemma 4 8B est installé sur le serveur de modèles partagé : le petit modèle visé (LFM2.5-1.2B) ne tourne plus.

![Une série enregistrée (Gemma 4 8B) : l'arbre du modèle face à la référence en 3D, puis une chaîne causale](docs/demo.fr.webp)

*Interface en français ; les questions et les nœuds des graphes restent en anglais, comme dans le cours.*

<details><summary>Interface en anglais</summary>

![A recorded run (Gemma 4 8B): the model's tree and the reference side by side in 3D, then a causal chain](docs/demo.webp)

</details>

*Une série enregistrée sur le vrai banc, ouverte en rejeu (aucun modèle lancé) : la grille des résultats, la réponse du modèle et la référence en graphes 3D, puis une chaîne causale.*

## Fonctions

- **Grille des résultats.** Toutes les séries enregistrées, question par question, dans une seule grille. Les questions de la prochaine série se cochent dans la même grille.
- **Rejouer, comparer.** Une série s'ouvre dans un panneau latéral : rejouer ses réponses enregistrées question par question, la comparer à une autre série ou reprendre ses réglages. Une série en cours remplit sa propre colonne à chaque question notée.
- **Détail.** Chaque question s'ouvre sur la réponse du modèle et la référence en graphes 3D (on les tourne, un nœud touché donne son nom ; 2D au choix), puis les vérifications échouées et la sortie brute.
- **Versions des consignes.** Les consignes système sont enregistrées en versions par famille de questions ; une modification non enregistrée est signalée dans le nom de la série.

## Méthode

- **Questions.** 28 en trois familles : 5 arbres d'indicateurs de performance, 6 chaînes causales, 17 QCM sur le cours, avec recherche dans ce cours (RAG).
- **Réglages.** Le modèle, le matériel visé (casque Quest 3, smartphone 8 ou 12 Go, portable 16 Go, poste 32 Go, serveur) et la consigne système. Le matériel fixe la taille de contexte ; les appareils où le modèle ne tient pas sont barrés.
- **Vérifications.** Chaque réponse est validée contre un schéma, puis vérifiée : structure de l'arbre ou de la chaîne, transitions autorisées entre types de nœuds, lettre exacte pour les QCM.
- **Score.** Score principal : nombre de questions entièrement correctes.

## Architecture

![Architecture du banc : le navigateur lance une série sur le serveur de l'école ; le banc cherche dans l'index du cours pour les QCM, interroge le modèle servi par Ollama, note la réponse JSON par des règles fixes, enregistre le résultat et affiche chaque question en direct](docs/architecture.fr.svg)

<details><summary>Diagramme en anglais</summary>

![Bench architecture: the browser starts a run on the school server; the bench searches the course index for multiple-choice questions, asks the model served by Ollama, scores the JSON answer with fixed rules, stores the result and shows each question live](docs/architecture.svg)

</details>

## Déploiement

- **Hébergement.** Conteneur Docker sur un serveur de l'école depuis juillet 2026, joignable seulement par le VPN de l'école ; pas de démo publique.
- **Modèles.** Le serveur Ollama partagé de l'école. Les modèles tournaient sur processeur en août 2026 ; le 16 novembre 2026, le serveur les chargeait sur GPU. Ces latences ne disent rien d'un casque.

## Limites et suite

- Les résultats ne sont pas publiés ici : les questions et les scores appartiennent à l'école.
- Pas encore fait : archiver le texte exact de la consigne avec chaque série, répéter une question pour mesurer la variance, garder la sortie brute des échecs complets.

## Pile technique

Python, uv, pydantic-ai, Pydantic, LangChain, Chroma, nomic-embed-text, Three.js, Docker Compose.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/?p=banc-slm) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
