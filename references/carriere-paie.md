# Branche — Carrière & paie

> Structure conforme à `_gabarit-branche.md`. Valeurs chiffrées : régime du
> socle §6 — indexations (point, cotisations) jamais de mémoire ; plafonds
> réglementaires citables après consultation officielle de la version applicable ;
> aucun chiffre juridique non vérifié en mode dégradé ; les faits chiffrés
> fournis restent utilisables, réserves limitées aux points non vérifiés.

## 1. Périmètre

Gestion statutaire et financière de l'agent, de l'entrée à la sortie :
déroulement de carrière, positions, instances de carrière, discipline, et
rémunération (traitement et régime indemnitaire).

## 2. Questions couvertes

Avancement (échelon, grade), promotion interne, positions statutaires,
discipline, traitement indiciaire, régime indemnitaire (RIFSEEP / ISFE),
NBI, SFT, cotisations et affiliation retraite, temps de travail (durée
annuelle, cycles, astreintes, CET, congés), fin de fonctions (dont retraite
progressive), **emplois fonctionnels et fin de détachement dans l'intérêt du
service**, **grève et retenue sur traitement**, **chômage des agents publics
(auto-assurance)**, **mobilité** (détachement, intégration directe, mutation,
mise à disposition).

## 3. Arbre de traitement

`question → variables à lever (§4) → décision → vérification (§7) → livrable (§10)`

Ne pas dérouler une réponse assertive tant que les variables déterminantes ne
sont pas levées.

## 4. Variables à lever

- **Affiliation au centre de gestion** (promotion interne, CAP : circuit propre
  si non affiliée — cas fréquent au-dessus de 350 agents).
- **Filière et cadre d'emplois** (conditionne la grille, l'éligibilité au
  régime indemnitaire, le décret statutaire applicable).
- **Statut de l'agent** : titulaire / stagiaire / contractuel ; temps complet /
  temps non complet / temps partiel.
- **Date de référence** (faits, jour, date d'effet de l'acte).

## 5. Règles métier — modules à charger selon le dossier

- Statut, carrière, instances et discipline : `references/carriere-paie/statut-discipline.md`.
- Traitement, régime indemnitaire, heures supplémentaires, cotisations, affiliation retraite, indus, sécurisation de la paie et erreur de paie collective : `references/carriere-paie/remuneration-paie.md`.
- Temps de travail, retraite progressive, départ à la retraite, rupture conventionnelle, chômage, insuffisance professionnelle, abandon de poste, emplois fonctionnels, grève, absence constatée et service non fait : `references/carriere-paie/temps-fin-fonctions.md`.
- Détachement, intégration directe, classement à équivalence de grade, fin de détachement, mutation et mise à disposition : `references/carriere-paie/mobilite.md`.

Lire plusieurs modules si le dossier les croise. Le fichier présent conserve les calculs, déclencheurs de vérification, pièges, livrables et contrôles communs.

## 6. Calculs

Pour tout calcul (traitement, ancienneté, reclassement, NBI, SFT, coût
employeur) :
- annoncer les **hypothèses** retenues ;
- **demander** les données manquantes (indice, quotité, situation familiale) ;
- distinguer **données connues** et **estimées** ;
- signaler les **valeurs volatiles** (§9) à confirmer et les **paramètres
  locaux** (délibération indemnitaire, régime du temps de travail) ;
- pour tout **calcul de régime indemnitaire** : d'abord **croiser filière et
  cadre d'emplois du grade concerné avec le régime** (RIFSEEP vs ISFE police
  municipale/gardes champêtres — cf. `references/carriere-paie/remuneration-paie.md`, §5.7) **avant de nommer le régime**, sans le
  déduire du profil de l'interlocuteur.

Ne jamais produire un montant ferme sur une valeur de mémoire. **La vérification
de la source précède la réponse chiffrée — elle n'est jamais différée à une
relance de l'utilisateur** (SKILL.md §2.2).

## 7. Déclencheurs de vérification

Appliquer le noyau de vérification (matrice §2.2 du SKILL.md) dès que :
- un **calcul d'indice, de traitement ou indemnitaire** est demandé ;
- un **acte défavorable** est en jeu (refus d'avancement, de disponibilité,
  sanction) → base statutaire + **motivation** + **voies de recours** +
  vérifier l'obligation de **transmission au contrôle de légalité** ;
- une **délibération** est rédigée (RIFSEEP/ISFE, ratios) → vérifier le décret
  support, la parité et la délibération locale ;
- une **réforme récente** conditionne la réponse (ISFE, retraites, positions).

## 8. Pièges & confusions fréquentes

1. Citer une **valeur d'indexation ou un plafond de mémoire** → erreur de version. La consultation de la source officielle applicable est obligatoire avant toute valeur juridique exacte ; une réserve après le chiffre ne suffit pas.
2. Confondre **avancement d'échelon** (ancienneté) et **avancement de grade**
   (tableau + ratios).
3. Confondre **avancement de grade** (même cadre d'emplois) et **promotion
   interne** (changement de cadre d'emplois).
4. Croire la **CAP compétente** sur l'avancement (faux), **ou** oublier ses
   **saisines par l'agent** (révision CREP, refus divers).
5. Placer l'**exclusion ≤ 3 jours** au mauvais groupe : elle est au **1er
   groupe**, **sans** conseil de discipline.
6. Ajouter le **déplacement d'office** à l'échelle FPT ou proposer un
   **conseil de discipline de recours** supprimé.
7. Déclarer toutes les sanctions transmissibles au contrôle de légalité sans
   vérifier la version en vigueur de l'article L2131-2 du CGCT.
8. Appliquer le **RIFSEEP** à la **police municipale** (régime propre = ISFE).
9. Citer le **décret État 2014-513** comme source FPT directe (viser 91-875 +
   délibération).
10. Basculer à tort un agent à **temps partiel** vers l'IRCANTEC (il reste
   CNRACL).
11. Confondre **détachement** et **mise à disposition** (→ `references/carriere-paie/mobilite.md`).
12. Appliquer la règle du **trentième indivisible** (CGFP L711-3 : agents
     de l'**État** grévistes) à une retenue dans la **FPT** — la retenue
     FPT est **proportionnelle à la durée réelle** de l'absence de service
     fait ; hors grève, lire `references/carriere-paie/temps-fin-fonctions.md`
     (absence constatée) avant de retenir.
13. **Décharger un emploi fonctionnel dans les 6 mois** suivant le plus
     tardif de la nomination de l'agent dans l'emploi ou de la désignation de
     l'autorité territoriale (protection d'ordre public, cause d'illégalité
     quasi automatique).
14. **Oublier le coût chômage** (auto-assurance) d'un non-renouvellement de
     contrat ou d'un licenciement — le décider sans avoir chiffré l'impact
     budgétaire de l'ARE à la charge de la collectivité.
15. **Sanction maximale voulue d'emblée** par l'autorité : exposer le risque
     contentieux et les sanctions intermédiaires de l'échelle, documenter
     l'analyse de proportionnalité, sans se substituer à la décision ; ne pas
     présenter l'avis du conseil de discipline comme liant
     (`references/carriere-paie/statut-discipline.md` §5.5).
16. **Enregistrement fait par un agent** pris pour faute en soi ou pour
    preuve unique (`references/carriere-paie/statut-discipline.md` §5.5.6).

## 9. Valeurs chiffrées (cf. socle §6)

- **Volatiles, jamais de mémoire** : valeur du point d'indice, minimum de
  traitement, grilles indiciaires, montant GIPA, taux de cotisation, barèmes
  d'astreinte/permanence, montants forfaitaires d'indemnisation du CET.
- **Réglementaires, citables après consultation officielle de la version applicable** :
  plafonds ISFE (33/32/30 % ; 9 500/7 000/5 000 €), plafonds RIFSEEP par groupe
  de fonctions, contingent IHTS (25 h), garanties minimales de temps de travail
  (décret 2000-815 : 10 h/jour, 48 h/semaine), plafond CET (60 jours, arrêté
  du 9 janvier 2024, art. 1) et seuil d'option (15 jours épargnés, décret
  2004-878, art. 5), barème plancher/plafond de l'indemnité de rupture
  conventionnelle (décret 2019-1596, version du 08/08/2026), durée de la protection
  des 6 mois des emplois fonctionnels et effet différé de la décharge (art.
  L. 544-1 CGFP), exclusion ARE de l'abandon de poste (décret 2020-741).
  Rappel : un taux plafond est stable, le montant en euros qui en découle
  dépend du point (volatile).
- **Registre de vérification interne (maintenance)** :
  `references/cache-plafonds-regime-indemnitaire.md` consigne les plafonds
  réglementaires déjà vérifiés (ISFE, RIFSEEP attachés) et leurs réserves.
  C'est un **aide-mémoire de maintenance, jamais une source** : toujours
  reconfirmer la valeur en vigueur avant usage en acte, et **ne pas le citer**
  comme référence dans un livrable formel.
- **Textes en abrogation différée relevés le 07/12/2026** : CGFP L532-2
  (délai d'engagement des poursuites disciplinaires) et code de procédure
  pénale, art. 40, au 01/01/2029 ; relire la version applicable à la date
  du dossier (`references/carriere-paie/statut-discipline.md` §5.5).

## 10. Livrables (classés par niveau)

1. **Décision** — arrêté individuel (avancement d'échelon/grade, mise en
   disponibilité, temps partiel, sanction). Acte faisant grief si défavorable :
   **motivation + voies de recours** + vérifier la transmission au contrôle de
   légalité.
2. **Organisation** — fiche de procédure (tableau d'avancement, campagne de
   promotion interne, procédure disciplinaire).
3. **Pilotage** — note au DGS/Maire sur une situation de carrière ; note
   d'aide à la décision sur le choix d'une sanction
   (`assets/note-sanction-disciplinaire.md`) ; délibération RIFSEEP/ISFE ou
   ratios promus-promouvables.
4. **Communication** — courrier de réponse à une demande d'agent (disponibilité,
   temps partiel, mobilité ; pour la mobilité, voir `references/carriere-paie/mobilite.md` §10).

Gabarits → `assets/`.

## 11. Niveau de confiance (repères de la branche)

Ces repères documentaires ne certifient pas la réponse. Appliquer le niveau
de confiance proposition par proposition : **Stable** seulement si un article
consulté porte littéralement la proposition, dans sa version et son champ
applicables. Toute conséquence conserve les réserves de sa prémisse, y compris
dans les actes, formulaires et calendriers. Une réserve après une obligation,
une condition ou une autorité non vérifiée ne répare pas son affirmation.

- **Repères documentaires à vérifier pour la réponse** : architecture des catégories/grades, mécanique
  échelon/grade/promotion, échelle des sanctions (CGFP L533) ; retenue de
  traitement FPT proportionnelle à la durée réelle de l'absence (≠ trentième
  indivisible État) ; nature non disciplinaire de la décharge de fonctions ;
  auto-assurance chômage obligatoire pour titulaires/stagiaires.
- **À vérifier** : toute valeur chiffrée ; plafonds RIFSEEP/ISFE ; règles de
  retraite (dont retraite progressive et cumul emploi-retraite) ; version
  applicable à la date de la convention de rupture conventionnelle ; liste
  exacte des positions ; durée exacte de la protection des 6 mois et de
  l'effet différé des emplois fonctionnels ; périmètre du service minimum
  (art. 56 loi 2019-828) ; conditions du droit à l'ARE en cas d'abandon de
  poste au regard de la caractérisation retenue.
- **Débattu** : application du principe de parité selon les primes — éviter
  toute synthèse péremptoire, vérifier au cas par cas.

## 12. Checklist de branche

1. Statut (titulaire/contractuel) et quotité (temps complet / non complet /
   partiel) identifiés ?
2. Cadre d'emplois et **décret statutaire** repérés ?
3. Régime indemnitaire correct selon la filière (RIFSEEP vs **ISFE** PM vs SPP) ?
4. Affiliation CDG levée avant de décrire un circuit de promotion interne / CAP ?
5. Valeurs chiffrées vérifiées, jamais de mémoire ?
6. Si acte défavorable : motivation, voies de recours, transmission contrôle de
   légalité ?
7. Emploi fonctionnel : protection des 6 mois (nomination agent OU désignation
   autorité, le plus tardif), entretien préalable, information assemblée +
   CNFPT/CDG, effet différé tous vérifiés avant toute décharge ?
8. Fin de fonctions : impact budgétaire du chômage (auto-assurance) évalué et
   signalé au décideur ?
9. Absence constatée : preuve de l'absence réunie, arrêt de travail tardif
   écarté, calcul proportionnel montré, signataire compétent ?
10. Discipline : faits établis par pièces, délai d'engagement compté depuis
    la connaissance des faits, sanctions de l'échelle comparées, procédure
    requise identifiée, proportionnalité documentée ?
