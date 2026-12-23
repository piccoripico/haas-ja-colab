# Haas Japanese Colab

Notebook Google Colab pour transcrire l'audio et la vidéo en japonais avec **Haas-ja-v1.5** de Third Intelligence.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/piccoripico/haas-ja-colab/blob/main/notebooks/Haas_Japanese_Colab_fr.ipynb)

## Fonctionnalités

- **Gratuit :** Fonctionne sur le GPU gratuit de Google Colab.
- **ASR japonais :** Utilise [`third-intelligence/Haas-ja-v1.5`](https://huggingface.co/third-intelligence/Haas-ja-v1.5) (~0.63B paramètres) avec robustesse au bruit et ponctuation améliorées.
- **Styles de sortie :** Basculez entre `intended` (par défaut) et `verbatim`.
- **Mode focus :** Fournissez un extrait de référence de 0.5–60 s d'un locuteur pour concentrer la transcription sur lui lorsque les voix se chevauchent.
- **Vocabulaire personnalisé :** Renforcez les noms et termes techniques avec des lectures optionnelles.
- **Moteur rapide en option :** `USE_FAST_ENGINE` est `False` par défaut ; activez-le pour les exécutions longues ou par lots (~2 minutes de compilation initiale sur Colab T4).
- **Horodatages et sous-titres :** `subtitle` génère un SRT avec des bornes de segments approximatives ; `none` désactive l'horodatage.
- **Traitement de fichiers longs :** Prend également en charge les longs fichiers audio et vidéo.
- **Prise en charge Google Drive :** Importez directement ou lisez depuis Google Drive ; le ZIP de sortie peut être enregistré sur Drive.
- **Sorties multiples :** TXT, Markdown, JSON, CSV, XLSX, SRT, manifest et ZIP.

## Utilisation

1. Choisissez `INPUT_MODE` dans **1. Settings** et ajustez les autres paramètres si nécessaire.
2. Sélectionnez **Runtime → Run all**.
3. Avec `INPUT_MODE = "upload"`, sélectionnez les fichiers dans **2. File selection / Google Drive mount**.
4. Le ZIP de sortie est téléchargé automatiquement à la fin du traitement.

## Style de sortie, mode focus et vocabulaire personnalisé

- `OUTPUT_STYLE` : `intended` (par défaut) produit un texte propre sans hésitations ; `verbatim` transcrit tout mot à mot.
- `USE_FAST_ENGINE` : active `haas_asr.fast.accelerate(model)` lorsqu'il vaut `True` (`False` par défaut).
- `ENABLE_FOCUS_MODE` / `FOCUS_SPEAKER_PATH` : laissez vide pour importer un extrait de 0.5–60 s à la section 2 ou indiquez un chemin sous MyDrive (ou absolu).
- `CUSTOM_VOCABULARY` : saisissez `Term=reading1,reading2; Term2=reading` (lectures généralement en kana ; `=reading` est facultatif).

## Modes d'horodatage

- `none` : aucune information temporelle.
- `subtitle` : SRT avec début/fin approximatifs des segments audio (pas d'alignement au mot).

## Décodeur

Haas-ja-v1.5 utilise uniquement TDT ; CTC n'est pas disponible.

## Fichiers longs

`CHUNK_SECONDS` contrôle la durée des segments internes pour les fichiers longs. La valeur par défaut est recommandée dans la plupart des cas.

## Interface localisée

Le modèle ASR lui-même est **uniquement destiné au japonais**. La localisation du README et de l'interface Colab couvre les **183 langues actives ISO 639 Set 1** (`sh` obsolète exclu).

L'anglais (`en`) est la source canonique de traduction. Le japonais (`ja`) est une traduction relue et copiée à la racine en tant que `README.md`. Les 181 autres langues sont traduites depuis l'anglais.

## Remarques

- Le notebook s'arrête si aucun GPU n'est disponible.
- La première exécution télécharge NeMo et le modèle (~1.29 GB).
- L'audio long est traité par segments internes, ce qui peut affecter la reconnaissance aux frontières.

## Source canonique et génération

Sources canoniques traduisibles :

```text
source/README.en.md
notebooks/Haas_Japanese_Colab_en.ipynb
```

`locales/en.json` est l'instantané canonique synchronisé. Le japonais est maintenu dans `locales/ja.json`.

```bash
python scripts/sync_from_english.py
python scripts/build_languages.py
python scripts/build_notebooks.py
python scripts/build_readmes.py
python scripts/check_repository.py
```

La maintenance des traductions est séparée de la CI habituelle.

## Licence

Ce dépôt est sous licence MIT. Le modèle Third Intelligence n'est pas redistribué ici et relève d'**Apache-2.0**. Les dépendances tierces conservent leurs propres licences.
