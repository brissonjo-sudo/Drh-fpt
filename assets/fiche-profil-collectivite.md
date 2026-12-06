# Fiche profil — collectivité

> Gabarit rempli lors du cadrage d'ouverture (SKILL.md §6.1). Le skill l'utilise
> pour calibrer ses réponses et cibler ses recherches. **Aucune donnée nominative
> d'agent, aucun nom d'interlocuteur.**

## Bloc profil (à recoller en tête de session)

```
PROFIL COLLECTIVITÉ — drh-fpt
- Type d'employeur : [commune / EPCI / département / région / CCAS / SDIS / OPH / …]
- Statut particulier : [aucun / Ville de Paris / métropole de Lyon / EPT Grand Paris /
  Aix-Marseille-Provence / Corse / CTU Martinique-Guyane / outre-mer / …]
- Effectif : [> 350 agents — préciser si connu]
- Affiliation au centre de gestion : [oui / non / inconnue]
- Filières notables : [police municipale, sapeurs-pompiers, médico-social, …]
- Organisation : [paie interne ou externalisée ; médecine interne ou conventionnée ; SI RH]
- Particularités : [texte libre]
```

## Complément (rubriques remplies au fil des conversations)

Chaque rubrique peut porter la mention `[confirmé | à confirmer — source, date]`.
Aucune donnée nominative : ni agent, ni interlocuteur, ni représentant syndical.

```
COMPLÉMENT PROFIL — drh-fpt
- Instances : [comité social et son périmètre ; établissements couverts ;
  organisations syndicales siégeantes / non siégeantes ; protocole d'accord ;
  calendrier des séances]
- Centre de gestion : [ce qu'il gère pour la collectivité : commissions
  paritaires, conseil médical, contrats de groupe, concours, …]
- Établissements rattachés employeurs distincts : [CCAS, … / aucun]
- Outils : [logiciel de paie et de carrière ; logiciel de finances ; suite
  bureautique et outils collaboratifs disponibles ; outils de formulaire
  autorisés]
- Forme des documents : [charte graphique ; modèles internes de référence ;
  circuit de signature et délégations ; conventions d'écriture ; usage local
  pour les délibérations ; références juridiques en notes ou dans le corps]
- Échéances structurantes : [scrutins ; changement de système d'information ;
  renouvellement de contrats collectifs]
```

## Modes de persistance

- **Recoller (par défaut)** : copier le bloc ci-dessus et le coller au début de
  chaque nouvelle conversation.
- **Mémoire Claude** : demander à Claude de mémoriser le profil (claude.ai, si
  la mémoire est activée).
- **Fichier local** : enregistrer le bloc dans `profil-collectivite.md` (Claude
  Code ou dépôt) ; le skill le relit à chaque session.

## Usage par le skill

Tant que le profil est présent, le skill ne redemande pas les variables connues
et **oriente ses recherches** (filières, statut particulier) en conséquence. En
cas de **statut particulier**, il déclenche une vigilance renforcée et cible les
textes propres avant de conclure.

Les rubriques du complément se remplissent au fil de l'eau, quand le besoin
apparaît. Une valeur trouvée par recherche web est marquée « à confirmer »,
jamais présentée comme acquise sans source.
