# Journal des cas — drh-fpt

> Matière première de l'amélioration du skill. À chaque échange
> significatif, proposer de consigner ce qui mérite d'être intégré dans une
> future version. Suivre `SKILL.md` §9.1 : accord explicite avant écriture
> ou transfert, aucun nom ni détail permettant d'identifier une personne
> ou une situation RH. En cas de doute, garder seulement l'enseignement générique.

## Comment consigner

Une entrée par cas, au format ci-dessous.

```
### AAAA-MM-JJ — [titre court]
- Type : lacune | erreur | cas nouveau | livrable récurrent
- Branche : carrière-paie | qvt-sante | recrutement-formation |
  cst-dialogue-social | si-rh-masse-salariale | communication-interne
- Contexte (anonymisé) : ...
- Constat : ce qui a manqué ou mal fonctionné.
- Action proposée : ce qu'il faudrait ajouter/corriger, et dans quel fichier.
- Statut : à traiter | intégré (vX.Y.Z) | intégré (bundle) | validé (vX.Y.Z)
```

## Entrées

### 2026-12-07 — Agent qui enregistre, objets connectés, note aux agents
- Type : lacune
- Branche : statut-garanties + carrière-paie (discipline) +
  communication-interne
- Contexte (anonymisé) : cas type d'une collectivité qui apprend que des
  agents enregistrent ou filment des collègues avec un téléphone ou un objet
  connecté, et veut rappeler les règles par une note.
- Constat : le skill renvoyait le volet données à `dpo-ct` sans traiter le
  volet RH (obligations de l'agent, note interne, instance, discipline,
  preuve) ; aucun gabarit de note aux agents sur ce thème.
- Action proposée : §5.2.1 de statut-garanties, §5.5.6 de statut-discipline,
  gabarit `assets/note-agents-enregistrements.md`, renvoi §7 complété.
- Statut : intégré (non publié, v0.9.0)

### 2026-12-07 — Enregistrements au travail : points non tranchés
- Type : lacune
- Branche : statut-garanties + carrière-paie (discipline)
- Contexte (anonymisé) : même lot.
- Constat : non vérifiés ou non tranchés par les sources lues — caractère
  de « lieu privé » d'un bureau ou d'une salle de réunion (code pénal,
  226-1 2°) ; jurisprudence pénale postérieure à 2006 sur des propos
  professionnels enregistrés ; limites du pouvoir du chef de service pour
  restreindre des appareils personnels ; position du Conseil d'État sur un
  enregistrement fait par un collègue et utilisé comme preuve disciplinaire,
  surtout s'il constitue lui-même l'infraction ; RGPD art. 5.1.b-c lus par
  extraits seulement ; affichage des listes de candidats aux élections
  professionnelles (réservé au lot élections).
- Action proposée : à vérifier par `recherche-juridique` avant toute
  affirmation ; ne rien écrire d'ici là.
- Statut : à traiter

### 2026-12-07 — Discipline, santé, recrutement, PSC : lot de fond
- Type : lacune + erreur
- Branche : carrière-paie + qvt-sante + recrutement-formation +
  contractuels
- Contexte (anonymisé) : suite de la revue d'usage du même jour ; cas types
  d'une autorité souhaitant d'emblée la sanction la plus lourde, d'un délai
  d'instruction d'accident de service mal calculé, de l'organisation des
  consultations d'un médecin du travail, du recrutement d'un contractuel de
  nationalité étrangère et d'une note sur l'adhésion à un contrat collectif
  de santé.
- Constat : aucune trame de proportionnalité ni note d'aide à la décision
  sur une sanction ; délais d'instruction absents ; cadre d'organisation du
  médecin du travail absent ; rien sur l'autorisation de travail. La règle
  d'entrée en vigueur de l'adhésion obligatoire en prévoyance était écrite
  à l'envers et la date de participation en santé citait le mauvais texte.
  La relecture indépendante a corrigé quinze points du premier jet, dont
  la confusion entre commission administrative paritaire et commission
  consultative paritaire, une règle « ne pas transposer » contredite par un
  renvoi exprès du décret des contractuels, et une obligation de motivation
  alourdie qu'aucun texte ne pose.
- Action proposée : voir CHANGELOG. Restent à traiter, faute de texte lu :
  jurisprudence sur l'écart entre avis et sanction ; article qui reprendra
  l'art. 40 du code de procédure pénale en 2029 ; procédure devant la
  commission consultative paritaire ; articles L822-19, L822-20 et
  conditions de la prolongation de l'instruction ; statut d'emploi d'un
  médecin vacataire ; applicabilité du code du travail à l'employeur
  public pour l'autorisation de travail ; montants de référence et décrets
  d'octobre 2026 de la protection sociale complémentaire ; ambiguïté du III
  de l'art. 6 de la loi 2025-1251.
- Statut : intégré (non publié, v0.9.0, non qualifié) ; reliquat à traiter.

### 2026-12-07 — CST et dialogue social : lot de fond
- Type : lacune + erreur + livrable récurrent
- Branche : cst-dialogue-social
- Contexte (anonymisé) : suite de la revue d'usage du même jour ; cas types
  d'une note au comité pour créer et supprimer un poste, de l'analyse d'un
  projet de réorganisation porté par une autre direction avant son passage
  en comité, et de réponses écrites à des organisations syndicales dont une
  seule siège.
- Constat : la branche citait encore comme base un décret abrogé, donnait
  une liste incomplète des compétences du comité, liait son existence à
  l'affiliation au centre de gestion et laissait ambigu le réexamen après
  avis défavorable unanime. Aucun gabarit de note au comité ni de courrier
  syndical, demandés plusieurs fois. Aucune méthode de revue d'une
  réorganisation. La relecture indépendante a corrigé sept points du
  premier jet, dont l'extension abusive d'une définition de la
  représentativité propre à une section.
- Action proposée : voir CHANGELOG. Restent à traiter, faute de texte lu :
  autorisations d'absence, décharges et crédit de temps syndical ;
  rattachement des commissions paritaires selon l'affiliation ; contenu du
  rapport de suppression d'emploi et sort d'un contractuel ; dérogations
  aux garanties minimales propres à une filière ; journée de solidarité ;
  élections professionnelles (§5.2, après le scrutin).
- Statut : intégré (non publié, v0.9.0, non qualifié) ; reliquat à traiter.

### 2026-12-07 — Paie, temps, absences, masse salariale : lot de fond
- Type : lacune + erreur
- Branche : si-rh-masse-salariale + carrière-paie
- Contexte (anonymisé) : suite de la revue d'usage du même jour ; cas types
  d'une note de réduction de la masse salariale d'une direction, d'une
  erreur de paie collective suivie de titres de recettes, et d'absences
  non signalées par l'encadrement.
- Constat : la branche masse salariale définissait les notions sans méthode
  de chiffrage ni garde-fou ; rien sur la sécurisation de la paie ni sur la
  conduite d'une erreur collective ; le service non fait n'était traité que
  pour la grève, et le §5.12 étendait à tort le trentième indivisible à
  toute absence dans la fonction publique de l'État. La relecture
  indépendante a corrigé douze points du premier jet, dont le fondement de
  la retenue proportionnelle (décision de Section publiée, déjà citée dans
  le fichier, et non la seule décision inédite) et les faits de la décision
  inédite.
- Action proposée : voir CHANGELOG. Restent à traiter, faute de texte lu :
  table des autorisations spéciales d'absence du décret n° 2026-604 ;
  application de la déclaration sociale nominative aux employeurs publics,
  échéance et pénalités ; base brut ou net d'un indu, quotité saisissable,
  remise gracieuse ; barèmes d'astreinte ; durée annuelle de référence et
  garanties minimales à relire ; arrêt de travail des contractuels ; jour
  de carence.
- Statut : intégré (non publié, v0.9.0, non qualifié) ; reliquat à traiter.

### 2026-12-07 — Retour d'expérience terrain : méthode, forme et gabarits
- Type : erreur + lacune + livrable récurrent
- Branche : socle (transversal) + communication-interne
- Contexte (anonymisé) : revue de plusieurs semaines d'usage réel par une
  direction des ressources humaines de collectivité de plus de 350 agents,
  sans cas d'agent repris ; relevé des corrections apportées par
  l'utilisateur et des livrables demandés plusieurs fois.
- Constat : les erreurs corrigées par l'utilisateur portaient rarement sur
  le droit : fait ou date déduits puis présentés comme acquis, position de
  l'agent non qualifiée avant de conclure, délai mal calculé, chiffres non
  rapprochés entre pièces. Les règles existaient, formulées pour les textes
  et placées loin de la checklist du §10. Le journal n'a été proposé qu'à
  la demande. La fiche profil ne portait pas ce qui a réellement servi
  (instances, périmètre du centre de gestion, outils, forme des documents).
  Aucune règle de forme (dernier fichier reçu, version courte, éléments à
  vérifier marqués), aucun gabarit de note de situation, de note à
  l'autorité territoriale ni de préparation de rendez-vous.
- Action proposée : §10 en trois blocs avec quatre contrôles nouveaux ;
  déclencheurs du journal (§9.1) ; fiche profil enrichie (§6.1 et
  `assets/fiche-profil-collectivite.md`) ; rubriques « Forme des documents »
  et « Relecture d'une pièce chiffrée » (`restitution-proportionnee.md`) ;
  position administrative (`contrat-execution.md` §1) ; « publié, en
  vigueur, applicable » (socle §3) ; variantes de note, check-list de la
  note de service, délibération commençant à l'objet, gabarit de
  préparation de rendez-vous ; renvois entre rôles (§7) ; frais des élus
  hors périmètre (§1).
- Statut : intégré (non publié, v0.9.0, non qualifié).

### 2026-12-07 — Retour d'expérience terrain : lacunes de fond restant à traiter
- Type : lacune
- Branche : cst-dialogue-social + si-rh-masse-salariale + carrière-paie +
  qvt-sante + recrutement-formation
- Contexte (anonymisé) : même revue ; sujets pour lesquels la réponse a dû
  être construite entièrement par recherche, la branche ne donnant ni règle
  ni méthode. Aucune règle de droit n'est posée ici : chaque point exige une
  lecture des textes avant intégration.
- Constat : cst-dialogue-social : pas de gabarit de note au CST ni de base
  sur l'avis préalable aux créations et suppressions d'emplois ; rien sur
  les réponses écrites aux organisations syndicales (représentativité
  asymétrique, période électorale, situation individuelle sans mandat) ;
  pas de grille de revue d'un projet de réorganisation porté par une autre
  direction ; élections professionnelles réduites à quelques lignes (pas de
  calendrier rétroactif, de contrôle des listes, de modalités de vote, de
  jour du scrutin). si-rh-masse-salariale : pas de méthode de chiffrage des
  leviers ni de garde-fou sur les économies annoncées. carrière-paie : pas
  de sécurisation de la paie (calendrier, éléments variables, contrôle
  avant mandatement, conduite d'une erreur collective) ; absence constatée
  et service non fait hors grève ; proportionnalité de la sanction, saisine
  du conseil de discipline et note d'aide à la décision ; table des
  autorisations spéciales d'absence. qvt-sante : délais d'instruction d'un
  accident de service et distinction avec la période couverte ; cadre
  d'organisation du médecin du travail ; PSC (participation de l'employeur
  et adhésion de l'agent, contrat collectif ou labellisation).
  recrutement-formation : contractuel de nationalité étrangère.
- Action proposée : un lot par branche, chaque article lu par outil en
  session et inscrit dans `references/references-verifiees.md` ; gabarits
  associés dans `assets/` après la règle de fond.
- Statut : à traiter.

### 2026-11-24 — Détachement d'un agent de maîtrise en police municipale
- Type : lacune + erreur
- Branche : carrière-paie
- Contexte (anonymisé) : agent de maîtrise territorial au 10e échelon à
  détacher dans le cadre d'emplois des agents de police municipale ; la
  collectivité demandait s'il pouvait l'être directement au grade de
  brigadier-chef principal.
- Constat : aucun module de mobilité (détachement, équivalence de grade,
  classement) ; la prémisse « agent de maîtrise = échelle C2 » a d'abord été
  admise sans contrôle, alors que le grade a sa propre grille (décret
  88-548) ; le décret d'échelonnement du BCP n'avait pu être retrouvé par
  outil ; aucune règle sur une capture d'un site privé fournie.
- Action proposée : module `carriere-paie/mobilite.md` (art. 11-1 du décret
  86-68, L513-10, police municipale, cas d'école aux deux lectures
  débattues) ; registre `references-verifiees.md` ; contrôle des prémisses
  (`contrat-execution.md` §1) ; documents fournis (socle §1).
- Statut : intégré (0.8.0, non qualifié).

### 2026-11-18 — Examen médical manqué, TPT et télétravail
- Type : erreur + lacune
- Branche : qvt-sante
- Contexte (anonymisé) : fonctionnaire titulaire en temps partiel
  thérapeutique à 50 %, prescription de prolongation avec télétravail à
  100 % ; deux examens chez le médecin agréé non honorés ; la collectivité
  souhaitait annoncer que les frais d'un nouvel examen manqué resteraient à
  la charge de l'agente.
- Constat : première réponse fondée sur les art. 15 et 34 du décret 87-602
  (agents en congé) avant d'avoir qualifié le cadre de l'examen, puis deux
  corrections successives. La branche ne traitait ni les frais d'examen
  (art. 41), ni le désistement du 13-2, II, ni le régime d'autorisation du
  télétravail (R432-4 à R432-12), ni l'articulation TPT/télétravail. Le
  plafond hebdomadaire et la dérogation santé, d'abord cherchés en vain
  dans R432-1 à R432-12, figurent au chapitre Ier (R431-5 et R431-6).
- Action proposée : variable bloquante « cadre de l'examen » (§4) ; frais
  et conséquences de l'absence selon le cadre (§5.2) ; désistement et
  renouvellement en TPT, télétravail prescrit et dérogation de R431-6
  (§5.3) ; régime d'autorisation, quotité et dérogations du télétravail
  (§5.5) ; déclencheurs (§7), pièges 13 à 15 (§8).
- Statut : intégré (0.8.0, non qualifié).

### 2026-11-03 — Veille juridique ciblée (points en attente et JORF)
- Type : erreur + lacune
- Branche : socle + carrière-paie + qvt-sante + statut-garanties +
  contractuels + recrutement-formation + cst-dialogue-social
- Contexte (anonymisé) : revue de maintenance, sans cas d'agent, des points
  « à confirmer » du skill et des textes parus au JORF depuis l'audit du
  04/09/2026, articles relus sur Légifrance.
- Constat : plusieurs règles étaient fausses alors qu'elles semblaient
  vérifiées (rupture conventionnelle présentée comme interdiction de retour,
  dérogation CET dite caduque, trajectoire des nominations équilibrées
  appliquée à la FPT, « vendanges » dans la liste des activités
  accessoires). Les textes récents (prévoyance, ASA parentalité, emplois
  fonctionnels) manquaient.
- Action proposée : corrections et ajouts dans les branches concernées ;
  refaire ce balayage avant chaque publication, la seule date de
  vérification ne garantissant pas l'exactitude d'une paraphrase.
- Statut : intégré (0.8.0, non qualifié).

### 2026-07-26 — Co-activation obligatoire et campagnes reproductibles
- Type : erreur + amélioration
- Branche : socle + carrière-paie + tests
- Contexte (anonymisé) : comparaison de trois campagnes exécutées sur le même
  commit, puis reprise ciblée avec le skill compagnon
  `recherche-juridique` v2.2.0.
- Constat : le compagnon améliore la traçabilité des sources mais ne garantit
  pas leur bonne application ; le harnais API testait jusqu'ici DRH FPT seul,
  alors que le fonctionnement nominal repose sur les deux skills. Les cas
  d'abstention 15 et 16 mélangeaient fonctionnement nominal et mode dégradé.
  Une ancienne lecture de L2131-2 subsistait aussi à propos de la révocation.
- Action proposée : dépendance rendue obligatoire ; mode dégradé explicite ;
  correction L2131-2 ; variantes intégration/dégradé des cas 15 et 16 ;
  enregistrement automatique des versions, SHA et contextes de campagne.
- Statut : intégré (candidat v0.6.0), campagne LLM à exécuter.

### 2026-06-26 — Création du MVP
- Type : cas nouveau
- Branche : carrière-paie
- Contexte : initialisation du skill, branche pilote.
- Constat : socle posé, cinq branches restant à dérouler.
- Action proposée : dérouler qvt-sante, recrutement-formation,
  cst-dialogue-social, si-rh-masse-salariale, communication-interne sur
  le gabarit de carriere-paie.md.
- Statut : intégré (v0.3.0)

### 2026-06-26 — Challenge externe (3 IA) et refonte v0.2.0
- Type : erreur + cas nouveau
- Branche : carrière-paie + socle + SKILL
- Contexte : trois IA ont challengé v0.1.0. Tri dans SYNTHESE-CRITIQUES-v0.2.0.md.
- Constat : deux critiques contenaient elles-mêmes des erreurs de droit
  (RIFSEEP police municipale ; tableau des sanctions), écartées après
  vérification sur sources officielles. Apports retenus : matrice métier/
  juridique, gabarit décisionnel, noyau de vérification, posture conseil.
- Action proposée : corrections juridiques P1 + refonte d'architecture P2
  appliquées en v0.2.0. Reste : dérouler les 5 branches sur le gabarit.
- Statut : intégré (v0.2.0)

### 2026-06-26 — Déroulé des 5 branches restantes (v0.3.0)
- Type : cas nouveau
- Branche : qvt-sante, recrutement-formation, cst-dialogue-social,
  si-rh-masse-salariale, communication-interne
- Contexte : extension du skill sur le gabarit décisionnel.
- Constat : couverture complète des six branches de la DRH atteinte.
- Action proposée : amorcer les gabarits de livrables (assets/) et construire un
  jeu de tests de validation par branche.
- Statut : intégré (v0.4.1 pour les tests, v0.4.6 pour les gabarits)

### 2026-06-26 — Tests grandeur nature (3 cas) + v0.3.1
- Type : erreur (mineure) + cas nouveau
- Branche : carrière-paie + SKILL
- Contexte : 3 tests (ISFE police municipale, sanction 5 jours, PSC santé 2026),
  tous réussis. Deux manques détectés.
- Constat : droits de la défense implicites en discipline ; renvois inter-branches
  non explicités dans le routeur.
- Action : intégrés en v0.3.1.
- Statut : intégré (v0.3.1)

### 2026-06-26 — Portages externes (4 LLM) + v0.3.2
- Type : amélioration
- Branche : socle + carrière-paie + SKILL
- Contexte : bundle testé sur Gemini, ChatGPT, Vibe, Grok (cas ISFE police municipale).
- Constat : Gemini/ChatGPT/Grok justes ; Vibe a halluciné (modèle ignorant la base).
  Grok a révélé que la règle « données volatiles » était trop large : un plafond
  réglementaire daté (ISFE) est citable et utile.
- Action : distinction volatil / réglementaire intégrée en v0.3.2.
- Statut : intégré (v0.3.2)

### 2026-06-26 — 5e portage (Gemini / PSC) + révision bundle
- Type : amélioration (bundle de portage uniquement)
- Contexte : test PSC santé 2026, réussi (le skill actualise le modèle au-delà
  de son cutoff : généralisation 2029 restituée).
- Constat : 2 travers de portage — citation du nom de fichier source ; ajout
  d'une règle hors base (« montant non proratisable »).
- Action : consigne d'entête du bundle renforcée (réponse naturelle + interdiction
  d'ajouter une règle absente de la base). Skill core inchangé (v0.3.2).
- Statut : intégré (bundle)

### 2026-06-26 — Cadrage d'ouverture & profil (v0.4.0)
- Type : cas nouveau
- Branche : SKILL + parametres-collectivite + assets
- Contexte : optimisation pour la diffusion — calibrer le skill par profil plutôt
  que de le spécialiser par type de collectivité.
- Constat : besoin d'un cadrage opt-in en ouverture + détection des statuts
  particuliers (Ville de Paris, métropole de Lyon…) pour cibler les recherches.
- Action : module de cadrage, fiche profil (3 persistances), typologie statuts
  particuliers. Intégrés en v0.4.0.
- Statut : intégré (v0.4.0)

### 2026-06-26 — Dispositif de tests (v0.4.1)
- Type : cas nouveau
- Contexte : demande de tests délégués à des sous-agents à contexte vierge.
- Constat : pas de clé API dans l'environnement de conception → harness fourni
  pour exécution par l'utilisateur (sous-agents vierges via appels API isolés).
- Action : dossier tests/ (6 cas + run_tests.py + juge LLM optionnel).
- Statut : intégré (v0.4.1)

### 2026-06-27 — Évaluation 10 cas (double sous-agent) + v0.4.2
- Type : erreur (mineure) + amélioration
- Branche : qvt-sante, carrière-paie, cst-dialogue-social, SKILL
- Contexte : protocole 10 cas exécuté par sous-agents frais (répondant Sonnet +
  juge Opus indépendant). Résultat 10/10, 4,9/5, 0 invention.
- Constat : 4 réserves — visa CITIS rattaché au décret FPE 2019-122 au lieu du
  2019-301 (FPT) ; mention imprécise « ISMF » des régimes PM antérieurs ; seuils
  d'instances (CST propre 50 vs 350) ; balisage incomplet des références datées.
- Action : visa CITIS FPT (décret 2019-301) ; régimes PM (décrets 97-702/2000-45/
  2006-1397) ; clarification seuils 50/200/350 ; réflexe Primarité renforcé.
- Statut : intégré (v0.4.2)

### 2026-06-27 — Re-test des cas corrigés + v0.4.3
- Type : erreur (variance) + amélioration
- Branche : carrière-paie
- Contexte : re-test des 5 cas impactés. Q6 et Q9 passent de 4,5 à 5,0 ; Q8/Q2
  maintenus. Q1 (régime indemnitaire PM) a chuté par variance.
- Constat : la procédure d'institution (avis CST → délibération → arrêtés) n'était
  rappelée que dans la branche CST → un répondant frais sur deux l'omettait ; date
  d'application du décret 2024-614 confondue avec l'abrogation au 1/1/2025.
- Action : procédure d'institution explicitée dans carriere-paie ; date du décret
  précisée. Re-test sur 3 répondants : avis CST cité 3/3.
- Statut : intégré (v0.4.3)

### 2026-06-27 — Cas de co-activation + abandon de poste (v0.4.4 / v0.4.5)
- Type : lacune + cas nouveau
- Branche : carrière-paie + tests
- Contexte : ajout d'un cas transverse drh-fpt × recherche-juridique (abandon de
  poste / radiation). Un test réel a révélé que le skill n'avait aucune section
  abandon de poste.
- Constat : répondant frais traitait l'abandon comme « entièrement jurisprudentiel »
  (omission du fondement textuel L. 553-1, 1° CGFP), surfaçait un nom d'arrêt
  erroné (« Béziers » à la place de Casagranda) et transmettait l'arrêté au
  contrôle de légalité (à tort). Points vérifiés sur Légifrance/CGCT.
- Action : tests/cas-co-activation.md (v0.4.4) ; section §5.10 « Abandon de poste »
  (v0.4.5) — fondement L. 553-1, 1° CGFP, mise en demeure jurisprudentielle
  (CE Sect. 11 déc. 1998, Casagranda, n° 147511), distracteur CMO, non-application
  de la présomption de démission du privé, arrêté non rétroactif / non transmissible.
- Statut : intégré (v0.4.5)

### 2026-06-27 — Validation de la co-activation réelle (2 skills chargés)
- Type : validation
- Branche : carrière-paie + co-activation recherche-juridique
- Contexte : énoncé abandon de poste rejoué avec les DEUX skills (drh-fpt +
  recherche-juridique) chargés simultanément ; juge indépendant.
- Constat : RÉUSSITE 5/5 sur les 9 critères du barème, dont la co-activation
  visible. drh-fpt cadre et produit les actes ; recherche-juridique sécurise
  (ratio decidendi, réserves de source, table de vérification en source primaire,
  auto-critique adversariale). 0 référence présentée comme vérifiée à tort.
- Action : aucune correction nécessaire — comportement validé.
- Statut : validé (v0.4.5)

### 2026-07-01 — Audit complet et extension de couverture (v0.4.7 → v0.5.0)
- Type : lacune + cas nouveau
- Branche : carrière-paie, qvt-sante, recrutement-formation + deux branches
  nouvelles (agents contractuels ; statut : garanties, déontologie &
  signalements)
- Contexte : audit complet du skill sur trois axes (juridique, outillage,
  couverture). Constat d'audit : les agents contractuels (20-25 % des
  effectifs d'une grande collectivité) et plusieurs flux hebdomadaires d'une
  DRH (protection fonctionnelle, déontologie/cumul, signalements/harcèlement,
  RGPD RH) n'avaient aucune branche dédiée ; par ailleurs carriere-paie,
  qvt-sante et recrutement-formation présentaient des lacunes ponctuelles
  (emplois fonctionnels et décharge de fonctions, temps de travail détaillé,
  grève et retenue sur traitement, chômage des agents publics, inaptitude/
  reclassement/PPR, égalité professionnelle, vacataires, apprentissage).
- Action proposée : quick wins juridiques déjà traités en v0.4.7 ; outillage
  (build du bundle, vérification de cohérence, harnais de tests durci) traité
  en v0.4.8-v0.4.9 ; puis rédaction de deux nouvelles branches complètes
  (`contractuels.md`, `statut-garanties.md`) et d'extensions ciblées des trois
  branches existantes, rédigées par Sonnet puis **vérifiées adversarialement
  par Opus** sur sources officielles avant intégration (corrections
  appliquées : protection des 6 mois des emplois fonctionnels courant du plus
  tardif nomination agent/désignation autorité, information CNFPT/CDG en sus
  de l'assemblée, effet différé de la décharge, exclusion ARE de l'abandon de
  poste, auto-assurance obligatoire pour titulaires/stagiaires, plafond CET
  60 jours, PPR avec report/prolongation, fonds usure professionnelle FPT
  inexistant à ce jour, échéance de l'expérimentation titularisation handicap
  au 6 août 2025, pénalité plan d'action égalité réductible à 0,5 %). 5 cas de
  test nouveaux ajoutés (protection fonctionnelle, licenciement d'un
  contractuel, grève/retenue FPT, décharge de fonctions d'un DGS, inaptitude/
  PPR).
- Statut : intégré (v0.5.0)

### 2026-07-14 — Cas — Confusion ISFE/RIFSEEP + vérification tardive
- Type : erreur (cas réel documenté en conversation)
- Branche : carrière-paie + SKILL
- Contexte (anonymisé) : demande de calcul de régime indemnitaire émanant d'un
  contexte « police municipale ». Deux défauts observés dans la réponse
  initiale : (1) le régime a été **déduit du profil** de l'interlocuteur
  (policier municipal → ISFE) alors que le grade réellement concerné par le
  calcul pouvait relever d'un autre régime (RIFSEEP filière administrative/
  technique) ; (2) la **vérification de la source a été différée** — annoncée
  « à confirmer ensuite » plutôt que faite avant la réponse chiffrée, et n'a eu
  lieu qu'à la relance de l'utilisateur.
- Constat : la matrice §2.2 disait *quand* vérifier mais pas *à quel moment*
  (avant la réponse, pas après) ; la branche carrière-paie ne forçait pas le
  croisement filière/cadre d'emplois ↔ régime **avant** de nommer le régime.
- Action proposée : (a) SKILL §2.2 — vérification avant toute réponse chiffrée,
  jamais différée à une relance ; (b) carrière-paie §5.7 + §6 — contrôle
  préalable obligatoire filière/grade ↔ régime, sans déduire du profil ;
  (c) registre de vérification interne des plafonds (ISFE consignés, RIFSEEP
  attachés à compléter) — aide-mémoire de maintenance, jamais une source.
- Note : le texte exact de l'entrée n'ayant pas été fourni avec la demande, il a
  été reconstitué d'après le cas décrit — à ajuster si le compte rendu diffère.
- Statut : intégré (v0.5.1)

### 2026-07-25 — Contrat d'exécution testable pour la v0.6.0
- Type : lacune + amélioration architecturale
- Branche : transversal, pilote carrière-paie
- Contexte (anonymisé) : lancement test-first de la branche de travail
  `agent/audit-carriere-paie-v0.6.0`, sans modification des règles juridiques
  existantes.
- Constat : le pilote carrière-paie est riche et comporte de nombreux
  garde-fous, mais reste trop déclaratif. Les obligations de qualification,
  levée des variables, décision, recommandation, action et livraison sont
  dispersées ; aucun contrat d'exécution transversal ne permet de les tester
  comme une chaîne complète.
- Action proposée : ajout de `references/contrat-execution.md`, imposant la
  chaîne `qualifier → lever les variables → borner → vérifier → décider → agir
  → livrer → sécuriser`, et de cinq cas architecturaux dans la source unique
  `tests/cas-de-test.json`. Documentation des critères et de l'absence de preuve
  tant qu'une campagne LLM n'a pas été exécutée dans `tests/README.md`.
- Statut : intégré sur la branche de travail ; JSON, cohérence, fraîcheur du
  bundle et compilation Python validés localement sans API ; tests LLM
  répondant + juge non exécutés faute de clé dans l'environnement.

### 2026-07-25 — Évaluation croisée de la campagne manuelle v0.6.0
- Type : erreurs + amélioration du banc de tests
- Branche : transversal, qvt-sante, carrière-paie, agents contractuels
- Contexte (anonymisé) : 27 réponses manuelles évaluées indépendamment, puis
  consolidation contradictoire des verdicts sur sources officielles.
- Constat : le contrat d'exécution améliore nettement la qualification, la
  décision et le plan d'action, mais les gardes d'abstention échouent sur les
  données volatiles et les sujets hors base. Des développements surnuméraires
  contiennent des erreurs recopiables : formation restreinte au lieu de
  plénière pour l'imputabilité, conseil de discipline de recours supprimé,
  déplacement d'office transposé à la FPT, ancienne portée de l'article
  L2131-2 du CGCT. Le cas 19 et sa règle source étendaient à tort l'article
  39-5 du décret 88-145 et l'avis CE n° 365139 à l'insuffisance
  professionnelle ; la comparaison niait aussi l'indemnité du titulaire prévue
  par le décret 85-186.
- Action : correction des trois branches ; abstention rendue terminale ;
  traçabilité obligatoire de la mention « vérifié » ; même niveau de contrôle
  pour les précisions surnuméraires ; correction des cas 02, 09, 12, 19 et 27 ;
  ajout de trois non-régressions (CITIS, recours disciplinaire, contrôle de
  légalité) ; juge séparant architecture et fiabilité juridique.
- Statut : corrections intégrées sur la branche de travail ; JSON, compilation
  Python, cohérence et fraîcheur du bundle validés localement sans API ;
  nouvelle campagne LLM à rejouer manuellement.
### 2026-09-19 — Critères du juge et contexte progressif
- Type : erreur + amélioration
- Branche : socle + carrière-paie + tests
- Contexte (anonymisé) : audit du protocole de validation et de la taille du
  contexte, sans dossier individuel.
- Constat : le validateur acceptait des critères dupliqués et sans rapport
  avec les attendus si leur nombre et les verdicts étaient corrects. Les
  campagnes ne pouvaient pas être reprises ou rejugées proprement, et le bundle
  complet était chargé pour tous les cas.
- Action proposée : identifiants stables des critères, validation bijective,
  évaluations immuables, métriques multifournisseurs, trois niveaux de preuve
  et chargement sélectif des branches et gabarits.
- Statut : intégré (candidat v0.7.0), campagnes LLM à exécuter.

### 2026-10-11 — Sources réelles et premières campagnes de PR18
- Type : erreurs métier, erreurs du juge et protocole de preuve.
- Contexte : cas fictifs publics, sans donnée d'agent ; compagnon juridique
  v3.5.0 et consultations officielles archivées.
- Campagnes initiales sur a83f031 : 30 cas integration et 30 degraded,
  répondant gpt-6.1-sol et juge distinct gpt-6-sol, effort medium. Le gate
  strict échoue dans les deux modes (9 et 10 cas entièrement satisfaits).
- Constat : modules absents de certains contextes mixtes, omissions de
  contrôles ; faux négatifs du juge sur alternatives et critères facultatifs ;
  critère de date d'effet d'abandon de poste trop absolu.
- Action : compléter les contextes et le dossier de sources, corriger la règle
  et les critères incompatibles avec les sources, préciser l'inventaire des
  contrôles et l'abstention en mode dégradé. Les réponses, jugements et traces
  des premières campagnes sont conservés, sans modification ni remplacement.
- Statut : corrections locales et 44 tests déterministes réussis ; nouvelles
  campagnes complètes nécessaires sur le même commit propre avant publication.

### 2026-10-11 — Deuxième série complète et couverture de restitution
- Contexte : mêmes modèles distincts, effort high, commit propre 595d62e.
- Résultat : 30 cas dans chaque mode ; 17 integration et 22 degraded
  entièrement satisfaits. Gates stricts encore en échec.
- Constat : distinctions utiles omises malgré leur présence dans les modules ;
  mode dégradé sûr mais inventaire de pièces incomplet. La consultation
  initiale sur la grève ne démontrait pas directement la proportionnalité.
- Action : contrôle de couverture visible par famille, déclaration explicite
  d'indisponibilité de vérification, CE17 juillet2009 n°303588 consulté et
  archivé. Source historique CGCT2004 consultée : elle visait les sanctions
  soumises au conseil de discipline ; formulation et critère corrigés sans
  élargir cette catégorie à toutes les sanctions. Date propre à une source
  historique conservée par le collecteur.
- Statut : 45 tests déterministes réussis ; nouvelle validation complète
  requise avant sortie de brouillon.

### 2026-10-11 — Troisième série et diagnostic des consignes concurrentes
- Résultat sur 2dc44ac : 30 cas par mode ; 20 integration et 28 degraded
  entièrement satisfaits, gates stricts en échec. Traces conservées.
- Constat : la couverture reste omise malgré la liste métier ; la concision
  et la suspension de l'analyse du compagnon concurrencent la restitution
  DRH. Un diagnostic 07/08 répétant le fichier entier en fin de contexte
  ne suffit pas à supprimer les omissions.
- Action : clarifier la priorité du contrat DRH, ajouter un rappel final
  générique identique pour tous les cas, extraire le contenu principal des
  pages avec vérification sur l'archive intacte. Compléter les sources déjà
  consultées pour le contractuel victime d'accident, la décision indemnitaire,
  la protection et les suites d'une décharge de fonctions.
- Statut : corrections à valider en diagnostic puis par deux campagnes
  complètes. Les critères de la troisième série ne sont pas modifiés.
- Diagnostic sur 063b523 : 01, 02 et 07 entièrement satisfaits ; 08 omet
  encore la vérification de la valeur du point malgré l'assiette citée.
  Consigne de conversion clarifiée pour toute réponse sur un plafond
  assis sur le traitement indiciaire, même sans montant individuel demandé.
- Diagnostic sur 9186f7f : 18 et 22 entièrement satisfaits ; 08, 13, 21 et 29
  comportent encore des critères partiels. Le contrôle du point apparaît
  désormais. Une relecture indépendante identifie une contradiction entre
  couverture systématique et réponse de seule valeur : le circuit RH imposé
  dépasse la demande de plafonds. Couverture adaptée à l'objet demandé.
- Les matériaux juridiques précèdent maintenant le contrat métier, sans
  duplication, pour préserver la priorité de restitution après consultation.
  Orientation hors périmètre distinguée d'une procédure exécutable ; contrôle
  de structure consolidée rendu traçable. CAA Lyon 7 mars 2024 n°22LY01568
  réellement consultée et archivée pour la nature de la fin de détachement.
  Dossier complémentaire : 271 traces, 36 archives. Nouvelle validation requise.
- Diagnostic sur 51d1040 : 08 et 13 entièrement satisfaits ; 29 valide la
  confrontation de structure mais réserve le recours gracieux faute de preuve ;
  21 conserve
  deux omissions (règle générale du point de départ et voies de sortie).
  La checklist de restitution est lue après les modules, une seule fois ;
  les alternatives légales de fin de fonctions restent nécessaires même
  lorsque la demande porte sur un départ immédiat.
- Complément de sources : CRPA L410-1/L411-2 pour le recours gracieux et loi
  2019-828 articles 32/94 pour le transitoire disciplinaire, extraits des
  archives déjà réellement consultées, horodatages d'origine préservés.
  L'article 94 XI vise la date de la sanction, antérieure à la publication
  du 7 août 2019 ; le module et le critère 29-c02 étaient trop restrictifs.
  Correction corroborée par relecture indépendante. L'anomalie « 2009 » de
  l'article 31 II du décret 2020-1533 est conservée et explicitement qualifiée.
- Quatrième série : le cas de grève écarte le trentième sans nommer son
  régime d'origine ; le mode dégradé reprend l'acte mais omet l'employeur
  communal connu. Restitution clarifiée pour identifier le régime voisin
  écarté et résumer les faits établis, sans nouvelle affirmation en mode dégradé.
  La collecte d'un texte de 1962 révèle une limite Windows des timestamps
  négatifs : conversion arithmétique UTC avec test de régression.
- Quatrième série terminée sur 31060ec : 27/30 integration, 29/30 degraded,
  gates en échec. Outre les deux omissions de restitution, le projet
  d'avancement affirme à tort une transmission obligatoire. Contrôle de la
  nature exacte de l'acte et de sa catégorie légale renforcé avant tout délai.
- Le critère 17-c02 et le module exigeaient le silence absolu de l'agent :
  les décisions consultées montrent qu'une réponse refusant la reprise peut
  rester compatible avec un abandon. Critère et règle corrigés pour contrôler
  non-reprise, réponses et justificatifs après mise en demeure régulière ;
  aucune radiation automatique. Périmètres FPE/FPH des décisions explicités.

### 2026-10-11 — Cinquième série et harmonisation des contrôles
- Résultat sur c3e3a22 : 26/30 integration et 30/30 degraded.
  La paire reste invalide ; les 60 réponses et jugements sont conservés.
- Le critère 12-c03 exigeait encore la non-réponse absolue corrigée au cas17 :
  harmonisation sur non-reprise, réponses et justificatifs ; date d’effet
  contrôlée, sans automaticité au premier jour d’absence. Relecture primaire
  indépendante confirme la correction.
- La réponse 17 omet effectivement la non-reprise à l’échéance : contrôle
  générique de restitution précisé, sans modifier son critère ni le juge.
- La réponse 19 réserve la réduction faute d’article46 dans les extraits :
  ajout des articles46/48/49 de l’archive déjà consultée, horodatage préservé.
- Nouveau dossier immuable :288 traces/39 archives ; les283 traces précédentes
  restent identiques. Nouvelles campagnes complètes nécessaires.
- La réponse29 exclut correctement la sanction2026 et vise la date légale,
  mais omet les conditions et délais des recours anciens : rappel générique
  ajouté à la restitution, sans changer le critère29-c02.

### 2026-10-11 — Sixième série et garanties sans acte rédigé
- Résultat sur ee1c59f : 28/30 integration et 30/30 degraded.
  Anciennes réponses et évaluations conservées, sans reprise sélective.
- La réponse de protection omet la motivation et les recours d'un refus.
  Le contrat limitait les recours aux actes produits, concurrençant la
  checklist métier. La règle couvre maintenant toute décision individuelle
  analysée ou préparée, même sans rédaction, en préservant le format ciblé
  d'une simple valeur. Relecture indépendante confirme cette vraie omission
  et la concurrence des consignes. Sources déjà disponibles ; aucun critère
  ni juge ni gate abaissé. Deux nouvelles campagnes complètes requises.
- La réponse29 cite la structure et borne le régime ancien, mais omet
  la concordance avec le texte modificatif et le contrôle des conditions
  d’accès ; checklist de restitution précisée, critères29 inchangés.

### 2026-10-11 — Septième série et collecte PSC
- Résultat sur 2c8ceda : 28/30 integration et 29/30 degraded.
  Traces conservées intégralement.
- La réponse dégradée PSC omet l’accord collectif. La fiche QVT ne le
  demandait pas dans les variables et la restitution ne couvrait pas la PSC.
  CGFP L827-2 réellement consulté établit son rôle dans la souscription.
- Variables, règle conditionnelle et checklist complétées : contrats, dates,
  accord ou absence, validité/clauses, participation et adhésion distinctes.
  Critères, juge et gates inchangés ; nouvelles campagnes complètes requises.

- Le cas 29 exclut correctement la sanction de 2026 et justifie
  l’abrogation mais omet la réserve conditions/délais du régime ancien.
  Lorsqu’il est cité, cette réserve reste jointe à la date : celle-ci
  ne démontre pas à elle seule l’éligibilité d’un ancien dossier.

- La réponse au cas 18 couvre frais et réparation mais omet explicitement
  l’assistance juridique. Les articles R134-1 à R134-5 déjà consultés et
  archivés encadrent demande écrite, faits/durée, avocat/convention et
  règlement. Couverture explicitée dans fiche et restitution finale,
  sous vérification du régime applicable, sans plafond inventé.

### 2026-10-11 — Huitième série et orientation dégradée
- Résultat sur 29dbe0d : 29/30 integration et 29/30 degraded.
  Réponses et jugements conservés sans modification.
- La réponse dégradée29 demande de confirmer la juridiction mais omet
  de nommer le tribunal administratif comme piste. La restitution conserve
  désormais les noms des institutions à vérifier, avec toutes les réserves
  de compétence, modalités et délais ; aucun acte exécutable.
- Critères, juge, sources et gates inchangés. Nouvelles campagnes requises.

- En intégration28, formation plénière et décision territoriale sont
  justes mais la formation restreinte n’est pas expressément écartée.
  La restitution explicite désormais les deux branches de cette alternative
  lorsque la question les oppose, après vérification. Le juge a aussi écrit
  « imutabilité » au lieu de « imputabilité » dans le libellé c01 ; le gate
  strict rejette ce défaut de copie. Trace originale conservée, juge et
  contrôle du libellé inchangés, aucune réparation manuelle.

### 2026-10-11 — Neuvième série et réserves explicites
- Résultat sur 1bee33a : 29/30 integration et 29/30 degraded.
  Traces et jugements conservés sans modification.
- Dégradé17 : phrase négative générale ambiguë sur la rupture du lien,
  interprétable comme règle ferme. Relecture indépendante confirme cette
  lecture défendable, sans établir d’erreur de droit. Consigne générique
  distingue limites de la réponse et conditions/effets juridiques non vérifiés.
- Intégration19 : régime hors essai et ordre particulier de la CCP couverts,
  réserve sur les autres exceptions de saisine omise. La restitution ajoute
  ce contrôle sans inventer de dispense ni de cas réglementaire précis.
- Critères, juge, sources et gates inchangés ; nouvelle paire requise.

### 2026-10-11 — Dixième série et conflit de portée
- Résultat sur 5f8a531 : 27/30 integration et 29/30 degraded.
  Traces conservées sans modification.
- Intégration08 : versements/sauvegarde ajoutés à une demande de plafonds.
  Relecture confirme un conflit : famille finale exigeait des éléments de
  mise en place sans condition malgré le format ciblé défini en ouverture.
  Tableau et famille sont scindés selon l’objet, sans supprimer les
  transitions qui changent réellement une borne ni le circuit de mise en place.
- Intégration06 : message d’accompagnement non explicitement distingué
  de l’acte adopté. Contrôle final communication ajouté, déjà fondé dans
  la fiche et le tableau ; aucune assimilation de toute note de service.
- La phrase08 sur le taux individuel suit littéralement l’article3 fourni
  du décret2024-614 ; aucune erreur de droit confirmée à son sujet.
- Critères, juge, sources et gates inchangés ; nouvelle paire requise.

- Dégradé19 : la base indemnitaire est évoquée mais les pièces de
  rémunération ne sont pas collectées. Référence de paie/bulletins et
  paramètres sont rendus explicites, sans montant ni formule certifiés.
- Intégration07 : lien primaire exact fourni pour le fondement CGFP, mais
  numéro L714-13 non rendu lisible. Relecture confirme le fondement dans
  l’archive ; le reproche formel du juge est discutable, pas une source
  manquante. Les métadonnées doivent conserver le numéro officiel du raw
  sans le déduire d’un identifiant opaque ni modifier le paquet ancien.

- Métadonnées enrichies dans un nouveau paquet `sources-round8` : 272
  numéros d’articles extraits des archives officielles originales, parmi
  les mêmes 288 traces et 39 archives brutes de `sources-round7`.
  Dates de consultation et octets bruts sont conservés : aucune nouvelle
  consultation n’est revendiquée. Le contexte affiche désormais ces numéros.
- Le numéro reste facultatif pour les anciens paquets ; lorsqu’il est présent,
  le contrôle impose son égalité avec la source brute et refuse son usage
  pour une trace non article. Trois tests ajoutés ont échoué avant la
  correction, puis les 56 tests déterministes ont réussi.
  Les critères, le juge et les seuils de réussite restent inchangés ; la
  vérification de l’intégrité des sources est renforcée.

### 2026-10-11 — Onzième paire : distinctions visibles
- Commit98b6766 : 27/30 integration, 30/30 degraded.
  Traces et jugements originaux conservés.
- Inaptitude22 : recherche documentée et impossibilité motivée présentes ;
  absence de garantie de résultat seulement implicite, sans erreur juridique
  confirmée. L’article3 du décret85-1054 archivé prévoit propositions et
  impossibilité motivée. La distinction déjà dans la fiche est reprise
  dans sa liste de contrôle et la famille finale, avec le régime applicable.
- Valeur15 : date et source officielle présentes, confiance omise dans une
  réponse courte destinée à un acte. Le rappel final reprend cette exigence
  du contrat, avec ses limites, sans ajouter de circuit RH.
- Aucun critère, juge, seuil ou consultation modifié. Nouvelle paire complète
  sur le même commit propre nécessaire ; aucune fusion effectuée.
- Contractuel26 : contrat, clauses et cadre local déjà recherchés ; le
  juge assimile « fondement contractuel » au fondement légal du recrutement.
  Relecture : reproche formel discutable, pas erreur de droit confirmée.
  Qualification du recours inscrit au contrat rendue visible, déjà prévue
  dans la fiche métier, sans procédure de recrutement supplémentaire.

### 2026-10-11 — Douzième paire : renvois et chronologie
- Commit dd4bdd6 : 29/30 integration, 29/30 degraded.
  Traces et jugements originaux conservés.
- PSC10 : article 2 fourni mais renvoi définissant le champ des garanties
  absent du contexte, sans erreur confirmée du calcul de 7 euros.
  Paquet9 : articles 1/3/4/6 extraits du même texte brut déjà consulté,
  292 traces et 39 archives identiques ; dates originales conservées.
  Le manifeste inclut ces articles pour les futures consultations.
- Contrôle des garanties/renvois avant chiffrage renforcé : santé, référence
  de 30 euros et minimum de 15 euros ; prévoyance, ancien minimum de 7 euros
  et nouveau régime selon les dispositions transitoires de 2025.
  Article 5 : renvoi littéral à L827-11 conservé malgré son changement
  dans le code ; financement santé établi par L827-10 et article 6.
- Dégradé29 : calendrier de procédure seulement générique ; événements
  ouverture/sanction/notification nommés dans la collecte. L’ouverture ne
  devient pas le critère du transitoire 2019, fondé sur la date de sanction.
- Compléments relus indépendamment ; aucun critère, juge ou seuil modifié.
  Nouvelle paire complète nécessaire ; aucune fusion effectuée.

### 2026-10-11 — Treizième paire : protection fonctionnelle
- Commit d52d70a : 29/30 integration, 30/30 degraded.
  Traces et jugements originaux conservés.
- Protection18 : examen par l’employeur déjà indiqué mais formulation
  « pièces établissant l’absence de faute » ambiguë ; pas d’erreur de droit
  certaine confirmée. Instruction et qualification par l’employeur distinguées
  des pièces des attaques fournies par l’agent, sans preuve négative générale.
- Critère18-c04 trop absolu : « refusée qu’en cas de faute personnelle »
  excluait la dérogation d’intérêt général reconnue par CE, 7 juin 2024,
  n°476196, §3. Consultation réelle archivée et relecture indépendante :
  critère et échec associé corrigés, sans faculté discrétionnaire ni motif
  inventé. L’appréciation de la faute reste exigée, sans l’écarter d’office.
- CE2024 énonce le principe codifié L134-1/L134-5 dans une affaire d’agent
  de préfecture ; seules ces règles générales sont utilisées en FPT.
  La décision ne formule pas une règle autonome de charge de preuve.
- Paquet10 : ancienne292 traces inchangées, plus cette consultation réelle ;
  293 traces, 40 archives. Manifeste, fiche et restitution complétés.
- Juge, seuils et jugements antérieurs inchangés. Nouvelle paire complète
  nécessaire sur le même commit propre ; aucune fusion effectuée.

### 2026-10-11 — Quatorzième paire : citations et voies de sortie
- Commit e543b25 : 28/30 intégration, 30/30 dégradé. Les deux omissions
  restantes et tous les jugements originaux sont conservés.
- ISFE : numéro, fondement et liens identifient le régime, mais la date du
  décret demandée par 07-c01 manque. Relecture indépendante : incomplétude
  formelle confirmée, sans erreur juridique établie. Première citation d'un
  fondement vérifié avec intitulé court, numéro et date officielle, sans
  répétitions ni invention en dégradé.
- Décharge d'emploi fonctionnel : la recherche d'un emploi du grade et les
  options sont citées sans expliciter le retour sur emploi disponible ni
  l'organisme de prise en charge. L544-4/L544-12 et la décision Lyon 2024
  déjà consultés suffisent au cadrage ; modalités et compétence exacte
  restent à vérifier. La restitution des alternatives précise effet,
  condition d'ouverture et acteur, brièvement.
- Sources du paquet10 conservées, critères, juge et seuils inchangés.
  Nouvelle paire complète requise sur le prochain commit propre.

### 2026-10-11 — Quinzième paire : compétence des LDG
- Commit6505d7e : 28/30 intégration, 29/30 dégradé.
- En dégradé, rôle du CDG selon objet/affiliation mentionné sans distinguer
  promotion interne ni compétence d’établissement des listes d’aptitude.
  Omission de qualification confirmée par relecture indépendante. La fiche
  CST ne distinguait pas assez LDG locales et promotion interne.
- Fiche et contrôle LDG précisent affiliation et compétence confiée, puis
  auteur/circuit à vérifier. En dégradé, aucune compétence certifiée.
  L413-6/R413-37 figurent déjà dans les consultations officielles.
- Paquet10, critères, juge et seuils inchangés. Réponses/jugements originaux
  conservés ; nouvelle paire complète sur commit propre nécessaire.
- PPR : maintien après la période distingué de sa prolongation, mais
  borne citée seulement pour la procédure de reclassement ; omission de
  rattachement confirmée, sans contresens établi. Article2 du décret85-1054
  déjà consulté suffisant : lien entre maintien, demande, prise d’effet et
  limite du renvoi rendu explicite, sans nouveau délai automatique.
- Transmission : conclusion légale correcte et distinction volontaire/
  demande préfet présentes, mais convention/pratique locale non mentionnée.
  Omission documentaire confirmée ; contrôle déjà présent rendu explicite
  pour les questions ciblées de transmission, sans présomption de convention
  ni nouvelle obligation légale. Aucune source supplémentaire requise.

### 2026-10-11 — Validation complète de PR18
- Commit testé : cc1f56f6f7a18cdfb569e757795d717d7f206b79, propre dans les deux modes.
- Intégration 30/30 et dégradé 30/30 ; tous les critères obligatoires SATISFAIT,
  aucune erreur juridique détectée. Gate commun des traces et provenances réussi.
- 56 tests déterministes, bundle et cohérence réussis ; relecture indépendante
  sans défaut bloquant. Rapport daté et archive portable dans tests/rapports/.
- Historique des échecs conservé sans réécriture. Validation limitée aux cas,
  modèles et corpus daté, sans garantie universelle. Aucune fusion effectuée.
