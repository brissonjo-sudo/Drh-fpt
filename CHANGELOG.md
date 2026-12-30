# Changelog — drh-fpt

Format : versionnage sémantique MAJEUR.MINEUR.PATCH.

## [0.9.1], 2026-12-22, candidate non publiée : données publiques de population

Correctif : `SKILL.md` §6. La strate démographique d'une commune se lit par l'outil
`commune` du serveur MCP `donnees-publiques` lorsqu'il est disponible, avec source,
millésime et date. Le seuil applicable reste vérifié par `recherche-juridique`, et la
population ne remplace pas l'effectif d'agents. Cadrage `dpo-ct` si `personne_physique`
ou `diffusion_partielle` vaut `true`. L'appel n'a lieu que si la strate est nécessaire,
après tout STOP ou réserve, et n'envoie que la commune. Une valeur douteuse ou un
serveur en échec ne tranche aucun seuil. Aucune campagne comportementale : candidate
non qualifiée. Origine : ADR 0048 du plugin `collectivite-territoriale` (0047 à
l'origine). Le serveur est facultatif : l'utilisateur l'ajoute lui-même, et sans lui la
consigne s'abstient.

Relecture du 30/12/2026 : chaque entrée de population est lue avec son propre statut,
son millésime et ses alertes ; seule l'entrée en vigueur à la date et pour le
périmètre demandés est retenue. Un décret identifié ne vaut pas contrôle du chiffre :
la valeur se vérifie dans la publication officielle avant tout usage opposable.
L'adresse de la source est citée. Une population fournie sans source reste à
confirmer, et l'appel ne constitue pas un profil de la collectivité.

`tests/cas-donnees-publiques.json` : douze cas sur retours d'outil fictifs,
écrits et non joués, hors de la suite figée et de son seuil.

## [0.9.0] — 2026-12-07 — Candidate non publiée — Retour d'usage : contrôle final, dialogue social, paie, discipline, santé, enregistrements

Mineure : six gabarits et plusieurs sections s'ajoutent. Cette candidate
regroupe les lots du 07/12/2026, issus d'une revue de sept semaines d'usage.
Les vérifications juridiques sont ciblées : les réserves et points non relus
restent indiqués dans les branches et le journal. Aucune campagne
comportementale : candidate non qualifiée.

Le premier lot porte sur la méthode et la forme des livrables. Les lots
suivants ajoutent et corrigent du contenu de fond.

### Modifié (auto-vérification et journal)
- Journal : bloc anonymisé par défaut ; accord explicite avant écriture ou
  transfert et retrait des indices indirectement identifiants.
- Copilot : contrôle final aligné sur la qualification de la position de
  l'agent, la provenance des faits, le calcul du délai et le rapprochement des
  chiffres. Aucun essai comportemental lancé.
- `SKILL.md` §10 : checklist réorganisée en trois blocs — Droit ; Faits,
  chiffres et délais ; Livrable. Les seize contrôles existants sont repris
  sans changement de fond et renumérotés. Quatre contrôles nouveaux :
  position administrative et situation de l'agent à la date des faits ;
  provenance de chaque date, chiffre ou fait du livrable ; cohérence des
  chiffres entre pièces ; forme du document. Le contrôle des échéances
  exige désormais un délai montré (point de départ et pièce, durée et
  source, computation, résultat) et distingue délai fixé par le texte et
  échéance locale, délai d'instruction et période couverte.
- `SKILL.md` §9.1 : déclencheurs explicites du journal des cas, proposition
  en une ligne hors réponse urgente ou sensible, pas de relance après
  refus, transmission au dépôt source depuis une copie en lecture seule.
- `SKILL.md` §6.1 : rubriques complémentaires du profil remplies au fil des
  conversations ; valeur issue d'une recherche web inscrite « à confirmer »
  avec source et date.

### Ajouté (forme des documents et gabarits)
- `references/restitution-proportionnee.md` : rubriques « Forme des
  documents » (document fourni, éléments à vérifier marqués, version courte
  et dossier détaillé, accessibilité, métadonnées) et « Relecture d'une
  pièce chiffrée ».
- `assets/fiche-profil-collectivite.md` : complément de profil (instances,
  centre de gestion, établissements rattachés, outils, forme des documents,
  échéances structurantes), sans donnée nominative.
- `assets/note-modele.md` : variantes « Note de situation » et « Note à
  l'autorité territoriale ». `assets/courrier-modele.md` : check-list de la
  note de service. `assets/deliberation-modele.md` : en-tête de séance et
  bloc de vote selon l'usage local, variante commençant à l'objet.
- **Gabarit** `assets/preparation-rendez-vous-modele.md`, enregistré dans le
  bundle, le chargeur de contexte, la fiche Copilot 04 et le README.

### Ajouté (qualification, sources, routage)
- `references/contrat-execution.md` §1 : position administrative et
  situation de l'agent à la date des faits, à relever ou à demander, jamais
  déduite de l'objet de la demande.
- `references/socle-sources-verification.md` §3 : « publié, en vigueur,
  applicable : trois dates distinctes ».
- `SKILL.md` §7 : renvois entre rôles pour les dossiers mixtes (données
  d'agents, outil, réorganisation d'un service de police municipale,
  remboursements sur rémunérations). §8 : garde-fous du questionnaire aux
  agents et de l'écrit de recadrage. §1 : indemnités et frais des élus
  déclarés hors périmètre.

### Journal
- `JOURNAL.md` : deux entrées du 07/12/2026, l'une intégrée ici, l'autre
  recensant les lacunes de fond restant à traiter par branche.

### Ajouté (enregistrements par un agent, objets connectés portés en service ; sources lues le 07/12/2026, non qualifié)
Articles et décisions lus par outil sur Légifrance le 07/12/2026, puis
relecture indépendante (28 affirmations relues ; dix corrections, quatre
réserves). Volets données et technique traités dans `dpo-ct` et `dsi-fpt`.
- `references/statut-garanties.md` §5.2.1 : aucun texte lu n'interdit en
  tant que tel à un agent d'enregistrer ; obligations mobilisables (CGFP
  L121-1, L121-6, L121-7, L121-10, L530-1) ; volet pénal en prudence
  étiquetée (code pénal 226-1, 226-2, 226-6 ; code civil art. 9 ; Cass.
  crim. 1990, 1997, 2006), sans affirmer ni infraction ni licéité pour une
  réunion de travail ; note interne fondée sur le pouvoir du chef de service
  (CE, 06/12/2002, n° 222816), limites non vérifiées ; consultation du CST
  qualifiée au cas par cas (L253-5 7° ; R253-7 1°). Rubriques liées alignées
  (variables, déclencheurs, piège 12, volatiles, livrables, confiance,
  checklist 8).
- `references/carriere-paie/statut-discipline.md` §5.5.6 « grief et
  preuve » : loyauté de l'employeur public (CE Section, 16/07/2014,
  n° 355201) ; pièce remise par un tiers (CE, 11/07/2025, n° 500738,
  inédit) présentée comme inférence ; cours administratives d'appel
  inédites citées comme illustrations, avec leur contexte ; méthode : ne pas
  fonder une sanction sur le seul enregistrement. Piège 8 du §5.5.5 ;
  `references/carriere-paie.md` piège 16.
- **Gabarit** `assets/note-agents-enregistrements.md` (trois options de
  règle interne, chacune avec sa réserve ; réunion enregistrée en méthode
  recommandée ; liste « à vérifier avant diffusion » : `dpo-ct`, `dsi-fpt`,
  CST, références), enregistré dans le bundle, la fiche Copilot 04 et le
  chargeur de contexte.
- `SKILL.md` §7 : le renvoi « enregistrement ou captation au travail »
  nomme désormais le volet RH qui reste ici, `dsi-fpt` pour l'outil et les
  appareils, `recherche-juridique` pour la qualification pénale.
- `references/references-verifiees.md` §11.

### Corrigé (enregistrements, 07/12/2026)
- Seconde relecture : l'arrêt de la chambre criminelle de 1997 porte sur
  des écoutes par un tiers, non sur un enregistrement par un interlocuteur ;
  la plainte de l'art. 226-6 est bornée aux infractions qu'il vise et ne
  régit ni la discipline ni un signalement ; le gabarit ne présente plus le
  rappel de l'obéissance comme rendant la note opposable et exige un cadre
  approuvé avant toute captation de réunion ; la méthode de preuve sépare
  captation, réutilisation et valeur probante. La décision Jamart (CE
  Section, 07/02/1936) a été relue sur ArianeWeb : elle fonde le pouvoir
  d'organisation du chef de service, pas une interdiction générale
  d'appareils connectés.
- `references/statut-garanties.md` §5.2 : obéissance hiérarchique sourcée
  au point d'usage (L121-10) ; §9 : ligne orpheline recollée, sans règle
  nouvelle.
- `references/communication-interne.md` §7 : le mot « accès », non établi
  par les extraits lus, est renvoyé à `dpo-ct`.
- Code pénal, art. 226-6 : la version actuelle s'applique jusqu'au
  31/12/2028 ; une nouvelle version entre en vigueur le 01/01/2029
  (ordonnance n° 2025-1091, art. 31) et maintient la plainte préalable. La
  formule « texte de reprise non identifié » du dossier de sources était
  inexacte.

### Ajouté (discipline, santé, recrutement, protection sociale complémentaire ; sources lues le 07/12/2026, non qualifié)
Articles lus par outil sur Légifrance les 06 et 07/12/2026, puis relecture
indépendante (97 affirmations relues ; quinze corrections, cinq réserves).
- `references/carriere-paie/statut-discipline.md` §5.5.1 : saisine et
  procédure du conseil de discipline (CGFP L532-5 à L532-10 ; décret
  89-677) ; §5.5.2 portée de l'avis, le cas d'une sanction plus sévère que
  la proposition étant présenté comme interprétation (aucun texte en
  vigueur ne le règle) ; §5.5.3 contrôle de proportionnalité (CE Ass.,
  13/11/2013, n° 347704) et grille d'analyse présentée comme méthode ;
  §5.5.4 signalement au procureur, indépendance des procédures, chose jugée
  au pénal (CE, 18/11/2022, n° 457565) ; §5.5.5 pièges, dont la sanction
  maximale voulue d'emblée par l'autorité. Effacement des sanctions :
  L533-5 et L533-6.
- **Gabarit** `assets/note-sanction-disciplinaire.md` (diffusion
  restreinte), enregistré dans le bundle, le chargeur de contexte, la fiche
  Copilot 04 et le README.
- `references/qvt-sante.md` §5.3 : accident de service et maladie
  professionnelle, délais de déclaration et d'instruction, prolongation,
  placement provisoire et retrait (décret 87-602, art. 37-2 à 37-10) ;
  §6 calcul d'une échéance d'instruction ; piège « délai d'instruction ≠
  période couverte ».
- §5.2 : médecin du travail (décret 85-603 ; L812-3 à L812-5) ;
  l'organisation du planning est présentée comme interprétation ; statut
  d'emploi d'un vacataire non vérifié.
- `references/recrutement-formation.md` §5.2 : contractuel de nationalité
  étrangère hors Union européenne (L321-1, R331-2, R331-3 ; décret 88-145,
  art. 39-1). Les obligations du code du travail sont données sous réserve
  expresse : leur applicabilité à un employeur public n'est pas tranchée
  par les textes lus (R5221-1, I, en sens contraire).
- `references/contractuels.md` : discipline des contractuels (décret
  88-145, art. 36, 36 A, 36-1, 37 à 37-4), dont le renvoi exprès de
  l'art. 37-1 à des articles du décret 89-677.
- `references/references-verifiees.md` : section 10.
- `references/carriere-paie.md` : piège 15, données volatiles, livrables et
  checklist alignés.

### Corrigé (discipline, santé, PSC, 07/12/2026)
- `statut-discipline.md` : délai d'engagement des poursuites, point de
  départ complété (« réalité, nature et ampleur », L532-2) ; article en
  abrogation différée au 01/01/2029, mention « référence stable » retirée ;
  rémunération pendant la suspension réglée par L531-2 à L531-4.
- `contractuels.md` §5.7 : durées d'exclusion et délai de trois ans
  sourcés, à la place de « à vérifier » et « par analogie ».
- `qvt-sante.md` §5.6 réécrit : participation de l'employeur (prévoyance au
  01/01/2025, santé au 01/01/2026 ; ordonnance 2021-175, art. 4) séparée de
  l'adhésion de l'agent ; adhésion obligatoire en prévoyance selon l'art. 6
  de la loi 2025-1251 : convention en cours se terminant avant le
  01/01/2029, dès son terme ; après, mise en conformité à cette date.
  L'ancienne phrase disait l'inverse. Ambiguïté du III de l'art. 6 signalée.
- `communication-interne.md` §5.2 et `socle-sources-verification.md` §3 :
  source et calendrier alignés. `statut-garanties.md` : art. 40 du code de
  procédure pénale signalé en abrogation différée.

### Ajouté (CST et dialogue social ; sources lues le 07/12/2026, non qualifié)
Articles lus par outil sur Légifrance le 07/12/2026, puis relus le même jour
par une relecture indépendante (sept corrections). Le §5.2 sur les élections
professionnelles n'est pas modifié : lot séparé, après le scrutin.
- `references/cst-dialogue-social.md` §5.5 « Saisine du CST » : cas de
  consultation de R253-7 (version du 01/08/2026), création d'emploi isolée
  (L313-1, aucun texte lu n'exige l'avis), création dans une
  réorganisation, suppression d'emploi (L542-2, L542-3), délibérations de
  temps de travail après avis (décret 2001-623).
- §5.6 « Préparer une séance » : convocation, pièces, quorum et seconde
  convocation, vote, réexamen, procès-verbal, suites (R254-35 à R254-74).
- §5.3 : tableau des droits syndicaux par catégorie d'organisation (locaux,
  réunions, heure mensuelle, affichage, distribution, numérique ; R213-24 à
  R213-66). La définition de la représentativité de R213-24 vaut pour la
  section des locaux : l'étendre ailleurs est signalé comme interprétation.
- §5.7 « Réponses écrites aux organisations syndicales » : règles de
  prudence étiquetées comme telles (aucun texte lu n'impose l'égalité
  d'information ni la neutralité en période électorale) ; situation
  individuelle d'un agent (L121-6, L121-7, CRPA L311-6), volet données
  renvoyé à dpo-ct.
- §5.8 grille de revue d'un projet de réorganisation porté par une autre
  direction et §6.1 couverture d'un cycle en équivalents temps plein
  (décrets 2000-815 art. 1 à 5 et 2001-623 ; L542-1, L542-4 à L542-6),
  paramètres locaux laissés à vérifier.
- **Gabarits** `assets/note-cst-modele.md` et
  `assets/courrier-organisations-syndicales-modele.md`, enregistrés dans le
  bundle, le chargeur de contexte, la fiche Copilot 04 et le README.
- `references/references-verifiees.md` : section 9 ; lignes ajoutées en
  section 8 pour CRPA L121-2, l'ordonnance 2015-682 (art. 13) et le décret
  2002-60 (art. 9) ; décret 2018-1048 inscrit « non vérifié » (contenu non
  rendu par l'outil).

### Corrigé (CST et dialogue social, 07/12/2026)
- §5.1 : décret n° 2021-571 signalé abrogé, renvoi au CGFP ; compétences
  remplacées par les huit domaines de L253-5 ; seuil de 350 agents détaché
  des textes du CST.
- §4 : l'existence d'un CST propre dépend de l'effectif (L251-5), non de la
  seule affiliation au centre de gestion.
- Réexamen (R254-68) : c'est le comité qui délibère de nouveau ; exclu
  après une seconde réunion tenue faute de quorum (R254-56).
- §5.3 : décret n° 85-397 signalé abrogé.
- `temps-fin-fonctions.md` §5.9 : garanties minimales, valeurs relues,
  renvoi au §5.8 de la branche CST.

### Ajouté (paie, temps, absences, masse salariale ; sources lues le 07/12/2026, non qualifié)
Articles lus par outil sur Légifrance le 07/12/2026, puis relus le même jour
par une relecture indépendante (douze corrections, sept réserves ajoutées).
- `references/si-rh-masse-salariale.md` : §5.5 contraintes juridiques qui
  bornent un levier (création et suppression d'emploi, CGFP L313-1, L542-1
  à L542-4, L542-6 ; CST, L253-5 ; caractère exécutoire, CGCT L2131-1) ;
  §6.1 méthode de chiffrage par levier ; §6.2 garde-fous contre les
  économies irréalistes ; pièges 6 à 12 ; checklist 5 à 8. La date d'effet
  d'une mesure est présentée comme une déduction.
- §5.2 : déclaration sociale nominative sourcée (CSS L133-5-3, R133-14,
  R243-6, L133-5-4), sous réserve : ces articles ne nomment ni les
  employeurs publics ni les fonctionnaires ; échéance à vérifier.
- `references/carriere-paie/remuneration-paie.md` : heures supplémentaires
  sourcées (décret 91-875 art. 2 ; décret 2002-60 art. 2 à 4 et 6 à 9), le
  rattachement au décret 2002-60 étant présenté comme une lecture ; titre
  de recettes (CGCT L1617-5) et son délai propre ; méthodes « Sécurisation
  de la paie » et « Erreur de paie collective ».
- `references/carriere-paie/temps-fin-fonctions.md` : section « Absence
  constatée et service non fait (hors grève) » (CGFP L711-1, L711-2 ;
  principe proportionnel posé pour la grève par CE Section, 17/07/2009,
  n° 303588, étendu hors grève par déduction, appuyée sur CAA Paris
  n° 17PA20981, inédite ; décret 87-602 art. 15, version du 01/08/2026, et
  art. 26-1) ; socle CGFP L622-1 à L622-5 des autorisations d'absence ;
  sources des cycles, astreintes et permanences (décrets 2001-623 et
  2005-542).
- **Gabarit** `assets/procedure-absence-constatee.md`, enregistré dans le
  bundle, le chargeur de contexte, la fiche Copilot 04 et le README.
- `references/references-verifiees.md` : section 8 (paie, temps, absences,
  masse salariale) ; l'avertissement d'en-tête est élargi.
- `references/carriere-paie.md` : modules, piège 12 et checklist alignés.

### Corrigé (07/12/2026)
- `temps-fin-fonctions.md` §5.12 : le trentième indivisible n'est plus
  présenté comme la règle de « toute absence » dans la fonction publique
  de l'État ; CGFP L711-3 le réserve aux agents de l'État grévistes.
- §5.9 : définition de la permanence alignée sur le décret 2005-542,
  art. 2 ; décret 2026-604 marqué « contenu non relu le 07/12/2026 ».

## [0.8.0] — 2026-11-24 — Candidate non publiée — Mobilité, registre d'identifiants, prémisses

Mineure : un module et une référence s'ajoutent. Reprend les entrées
« Non publié — v0.7.1 » du 17/10 au 18/11/2026. Aucune campagne
comportementale : non qualifiée.

### Ajouté (contrôle des prémisses et documents fournis, 24/11/2026, non qualifié)
- `contrat-execution.md` §1 : toute prémisse statutaire de l'utilisateur
  (échelle, grade équivalent, catégorie, cadre d'emplois) est vérifiée par
  lecture du texte, par exception au classement « Connues » du §2. Non
  confirmée : variable bloquante. Contredite : corrigée en citant le texte,
  sans la redemander.
- `socle-sources-verification.md` §1 : un document fourni relève de trois
  catégories, autonomes du compagnon : site officiel (piste), site privé
  (fait déclaré ; montant ou grille repris seulement avec « non vérifié »),
  pièce du dossier (fait de l'espèce, régularité contrôlée au regard des
  textes). Renvoi à `recherche-juridique` conservé en complément.

### Ajouté (registre d'identifiants, 24/11/2026, non qualifié)
- **Registre** `references/references-verifiees.md`, version 1 limitée au
  module mobilité : statuts et échelonnements des agents de maîtrise
  (88-547, 88-548) et de la police municipale (2006-1391, 94-733), échelles
  de catégorie C (2016-604), décret 86-68, articles du CGFP et deux
  décisions. Identifiants renvoyés en session par l'API Légifrance ou PISTE ;
  lignes sans lecture marquées « non vérifié » (CSI L511-6, décret 85-986
  art. 26-1). Couvre la mobilité seulement ; une référence absente et non
  lue par outil en session se réserve ou se retire. Décret 2016-596 lu par `/consult/legiPart` direct (`get_text`
  en échec) : son art. 13 renvoie au décret 86-68.
- Avertissement en tête : piste de localisation, jamais preuve de lecture en
  session. `SKILL.md` §3 : consulter le registre pour localiser, puis lire le
  texte par outil.
- Enregistrement : chargeur de contexte (`references-verifiees`), bundle
  (avant la restitution), préambule du bundle, README, test.

### Ajouté (module mobilité, 24/11/2026, non qualifié)
Articles lus sur Légifrance le 24/11/2026 (API officielle), versions en vigueur.
- **Module** `references/carriere-paie/mobilite.md`, au gabarit des branches :
  détachement et intégration directe (CGFP L511-5 à L511-7, L513-7 à
  L513-12), classement à équivalence de grade, règle subsidiaire de l'indice
  sommital et ancienneté (décret 86-68, art. 11-1 à 11-4), situation acquise
  dans l'origine (L513-10), durée, renouvellement et fin du détachement
  (art. 7 à 10, L513-23 à L513-26), mutation et mise à disposition (L512-6,
  L512-7, L512-23 à L512-25), police municipale (décret 2006-1391 : formation,
  agrément, avancement au BCP), BASCULE vers dpm-fpt pour l'opérationnel.
- **Cas d'école** (§6) : agent de maîtrise au 10e échelon détaché en police
  municipale. Grilles lues (décrets 88-548, 2016-604, 94-733). Deux lectures
  **débattues**, avec critères pour et contre (méthode CE, 25/05/2018,
  n° 410972, rendue pour l'État) : gardien-brigadier par équivalence
  (12e échelon C2) ou BCP par l'indice sommital (6e échelon). Un agent au
  11e échelon ou au-delà sort de la première. Sécurisation recommandée
  (avis du CDG ou de la DGCL, projet d'arrêté à valider), sans trancher ;
  deux voies vers le BCP.
- **Revue indépendante** (24/11/2026) : remise à disposition anticipée
  (CGFP L513-21) et réintégration au terme initial (décret 86-68, art. 10) ;
  grade transitoire de chef de police (décret 2006-1391, art. 27 ; décret
  94-733, art. 2) ; détachement hors cadre d'emplois exclu de l'art. 11-1 ;
  L511-3 et art. 10 complétés ; recevabilité et données connues ou estimées
  au §6 ; voies et délais de recours au §10.
- Enregistrement : routeur `SKILL.md` §7, `carriere-paie.md`, chargeur de
  contexte (`carriere-mobilite`), bundle, fiche Copilot 06, README, tests.

### Ajouté (cas du 18/11/2026, examen médical manqué, non qualifié)
Articles relus sur Légifrance les 17 et 18/11/2026, versions en vigueur.
- **Variable bloquante** (`qvt-sante.md` §4) : cadre d'un examen par un
  médecin agréé (contre-visite, CLM/CLD, TPT, aptitude, CITIS) à qualifier
  avant toute mention de sanction.
- **Frais et absence** (`qvt-sante.md` §5.2) : frais d'examen à la charge
  de la collectivité (décret 87-602, art. 41), aucune base identifiée pour
  les imputer à l'agent ; conséquences de l'absence selon le cadre
  (art. 15, 34 et 13-2, II).
- **TPT** (`qvt-sante.md` §5.3) : absence injustifiée à l'examen = désistement
  de la demande ; application au renouvellement à faire valider ;
  télétravail prescrit au-delà de trois jours : dérogation santé de R431-6,
  1°, après avis de la médecine préventive ou du médecin du travail ; seul
  reste non tranché le refus pour incompatibilité (R432-6) après cet avis.
- **Télétravail** (`qvt-sante.md` §5.5) : régime d'autorisation (CGFP
  R432-2, R432-4 à R432-12) ; plafond de trois jours par semaine et deux
  jours de présence (R431-5) ; dérogations, dont santé ou handicap après
  avis de la médecine préventive ou du médecin du travail, six mois au plus,
  renouvelable (R431-6).
- Déclencheurs (§7), pièges 13 à 15 (§8).

### Corrigé (veille juridique ciblée, 2026-11-03, non qualifié)
Points en attente du skill et balayage du JORF du 04/09 au 03/11/2026.
Articles relus sur Légifrance, version en vigueur au 03/11/2026.
- **Rupture conventionnelle** (`temps-fin-fonctions.md` §5.9, socle) : la
  règle de CGFP L552-4 est une **obligation de rembourser l'indemnité** en
  cas de recrutement dans le même versant dans les 6 ans, et non une
  interdiction de retour. Procédure, exclusions et barème issus des décrets
  n° 2026-745 et 2026-746 (en vigueur le 08/08/2026) ; plancher et plafond
  abaissés (plafond de 1/12 à 1/24 par année d'ancienneté).
- **CET** (`temps-fin-fonctions.md`) : les jours épargnés au-delà de 60 au
  titre de la dérogation 2024 **peuvent être maintenus** (arrêté du
  9 janvier 2024, art. 2, en vigueur) ; la mention « caduque » est retirée.
  Plafond de 60 jours rattaché à l'arrêté (art. 1).
- **Nominations équilibrées** (`qvt-sante.md` §5.7) : la trajectoire de
  +3 points **ne vise pas la FPT** ; le taux de 50 % s'applique aux emplois
  territoriaux au prochain renouvellement général des assemblées ; seuil de
  la trajectoire à 40 % (et non 37 %) ; dispense de contribution supprimée
  au 01/01/2027 ; seuil de 3 emplois fonctionnels.
- **PSC prévoyance** (`qvt-sante.md` §5.6, socle) : adhésion obligatoire aux
  garanties minimales (loi n° 2025-1251, CGFP L827-6 et L827-11) ; décrets
  n° 2026-986 et 2026-987 du 23/10/2026, application au 01/01/2029 ou au
  terme de la convention en cours.
- **Cumul d'activités** (`statut-garanties.md` §5.2) : liste de R123-8
  rectifiée (« vendanges » retiré, absent du texte) et complétée des 12° et
  13° (décrets n° 2026-409 et 2026-1011).
- **Fonds de prévention** (`qvt-sante.md` §5.8) : le FNP AT/MP de la CNRACL
  existe (L814-1) ; seul un fonds FPT d'usure professionnelle reste en
  préfiguration.
- **Livre V du CGFP** (socle, `contractuels.md`) : non publié au 03/11/2026 ;
  le titre X du décret 88-145 reste en vigueur.
- Points « à vérifier » désormais sourcés : rémunération CMO/CLM/CLD
  (L822-3, L822-8, L822-15), disponibilité d'office (décret 86-68, art. 19),
  traitement en PPR (décret 85-1054, art. 2-1), indemnité de fin de contrat
  (L554-3, décret 88-145, art. 39-1-1), plafonds ISFE, CST (R211-40,
  R211-62, R211-64), état du PJL apprentis n° 438 (non promulgué),
  renvoi de l'art. 9-2 du décret 88-145 (toujours non corrigé).

### Ajouté (veille juridique ciblée, 2026-11-03, non qualifié)
- ASA liées à la parentalité (décret n° 2026-604, applicable au 01/01/2027).
- Emplois fonctionnels de direction : décret n° 2026-484 et plafonds
  RIFSEEP (décret 91-875, art. 1-1).
- Cumul emploi-retraite CNRACL (décrets n° 2026-1016 et 2026-1017), date
  d'effet à confirmer.
- Jurisprudence du CE : n° 498763 (exécution d'une annulation de prime),
  n° 510479 (lanceur d'alerte), n° 514106 (mandat d'administrateur et
  activité lucrative), n° 495977 (interdictions de L123-1 sans activité
  réelle), n° 495978 (date de consolidation non motivée).
- Socle : PLFSS et PLF 2027 dans les réformes à surveiller.
- Registre des plafonds : RIFSEEP des attachés renseigné (arrêté du 3 juin
  2015, art. 2 et 5), colonne Île-de-France ou hors Île-de-France à
  trancher.

### Arbitrage des 4 points ouverts du décret n° 2026-705 — 2026-11-03 (non qualifié)
- Méthode : quatre répondants (Claude Opus et Sonnet, Codex gpt-6.1-sol et
  gpt-6.1-terra, effort high), juges croisés (Codex gpt-6-sol sur Claude,
  Claude Opus sur Codex), dossier de sources commun pour ménager PISTE.
- Durées d'arrêt (art. 15) : plafonds de 31 et 62 jours (CSS R. 162-1-7-1)
  pour les prescriptions établies depuis le 01/09/2026, hors Mayotte
  (décret 2026-498, art. 2) ; dérogation motivée, prescripteurs de la
  prolongation ; « durée probable » maintenue dans l'avis (R. 321-2).
- Art. 28 : extension au congé de maladie ordinaire retenue comme
  interprétation, sans sanction fondée sur ce seul texte.
- Contractuels : renvoi de l'art. 9-2 du décret 88-145 probablement erroné,
  non opposable en l'état ; grave maladie (art. 8) détaillée, avis du
  conseil médical à l'octroi, abstention sur l'articulation avec la durée
  de l'avis d'arrêt ; effet du plafond sur le traitement du contractuel
  laissé en interprétation.

### Congés pour raison de santé — décret n° 2026-705 — 2026-11-03 (non qualifié)
- QVT/santé §5.2 et §5.8 : avis de la formation restreinte du conseil
  médical supprimé pour le renouvellement d'un CLM ou d'un CLD après
  épuisement du plein traitement (décret 87-602, art. 5, I, 2° abrogé et
  art. 26, à compter du 01/09/2026) ; autres consultations rappelées, dont
  l'avis maintenu pour l'ultime période de congé rétribuée (art. 32).
- QVT/santé §5.3 : avis d'arrêt (art. 15), CLM/CLD dans la limite de six
  mois (art. 26), contrôle administratif (art. 26-1), activité rémunérée
  (art. 28, portée à confirmer), préparation de la reprise (art. 31-1, au
  01/01/2028), formation pendant le congé (art. 31-2), examen à distance
  (art. 34-1), CITIS (art. 37-2, 37-9-1, 37-15 abrogé) ; transitions de
  l'article 11 ; LEGIARTI et date de consultation pour chaque article.
- Contractuels (décret 88-145, art. 7, 8, 9-2, 12) : renvois au décret
  87-602 ; champ de l'article 9-2 laissé en point de contrôle.
- Écarté : rémunération en CLM du IV de l'article 11 (décret 2010-997,
  agents de l'État). Durées d'arrêt du code de la sécurité sociale non
  relues, laissées en points de contrôle.
- Socle : puce « Instances médicales » mise à jour ; tests de contrat
  `tests/test_decret_2026_705_contract.py`.

### Portage des correctifs locaux du 13/10/2026 — 2026-11-03 (non qualifié)
- Règles revérifiées sur Légifrance (versions en vigueur au 03/11/2026) :
  ISFE, exceptions de l'article 6 du décret 2024-614 sans la NBI et
  distinction avec le RIFSEEP ; emploi fonctionnel, quatre options de L544-4
  et gestionnaire de la prise en charge (L542-6/L542-7) ; PPR, report initial
  par accord et reports liés aux congés (décret 85-1054, art. 2) ; CST, avis
  du collège employeur et réexamen après vote unanime défavorable (R252-37,
  R254-65, R254-66, R254-68).
- Temps partiel thérapeutique mis à jour selon le décret n° 2026-705
  (art. 13-1, 13-2, 13-5 et 13-8 du décret 87-602, transition au 01/08/2026).
- Couverture finale : recherche effective avant licenciement, issues selon
  l'affiliation, répartition de la preuve en dégradé, version applicable à
  la date de référence et maquette conditionnelle non exécutable.
- Harnais : admission selon le quota Claude (`tests/quota_guard.py`),
  précontrôles de lancement, refus des sources en qualification dégradée,
  traces Codex mal formées rejetées avec leur trace annotée ; juge recentré
  sur les doutes de conformité aux critères. Barème de développement 07-c06 :
  sigle historique ISMF admis.
- Non repris : rapport de qualification du 13/10 et ses archives, devenus
  caducs depuis la clôture du jeu A.
- Provenance de L274 : nom du dossier d'archive locale retiré du module,
  signalé comme résidu par `scripts/build_copilot.py --check`.

### Portage Microsoft 365 Copilot — 2026-11-03 (non testé dans Copilot)
- Agent Builder : [guide de création](copilot/README.md), instructions
  condensées sous la limite de 8 000 caractères et 16 fiches .docx générées
  par `scripts/build_copilot.py` depuis les références, sans changement du skill.
- Vérification par recherche web limitée à 4 sites officiels, en remplacement
  du compagnon `recherche-juridique` ; recette de 8 cas reprise des tests.
- Variantes locales possibles dans `copilot/<collectivité>/`, non versionnées ;
  le contrôle de taille des instructions les couvre.

### Licence EUPL 1.2 (2026-11-01)
- Passage à l'EUPL 1.2 : textes officiels de la Commission européenne
  (anglais dans `LICENSE`, français dans `LICENCE.fr.txt`) ; versions
  antérieures inchangées ; aucun changement de comportement.

### CIA et départ à la retraite — 2026-10-21
- Réponse ministérielle du 22/05/2025 (question écrite n° 01222, Sénat,
  consultée le 21/10/2026) : absence d'indemnité de départ instituée et CIA
  strictement conditionnel au régime de l'agent, sans prime ad personam ni
  régularisation après coup d'un versement dépourvu de base ; doctrine
  administrative subordonnée à la loi et au décret.
- Réponses ministérielles explicitées dans la hiérarchie des sources et
  ajout d'un cas de non-régression « prime de départ en retraite ».

### Corrections locales après clôture du jeu A — 2026-10-17
- M6, après diagnostic L3b : propagation des réserves ligne par ligne dans
  les livrables opérationnels, contrôles ouverts en mode dégradé et passe
  finale de propagation ; méthode seule, sans nouvelle règle de droit.
- Relecture L1 : communication disciplinaire du témoignage demandé, inférence
  CRPA explicitée, champ et objets de L131-8, provenance archivée de L274,
  confiance par proposition et contrat à durée indéterminée selon L332-10 ;
  suppression du double saut de ligne dans les huit rubriques §11.
- C1–C8 : cumul déclaratif et réserves, recrutement et décompte du CDI,
  indus et recouvrement, avis distincts taux/LDG, accès aux pièces et
  assistance disciplinaire, prise en charge/aménagements et réserves retraite.
  Sources : pack PISTE du 16/10/2026 ; L274 collecté le 17/10/2026.
- C9 : télétravail, circuit d’avis de la formation spécialisée selon R432-1
  et L253-6 ; retrait du renvoi périmé au décret 2016-151.
- Méthode M1–M5 : fidélité au texte et aux exceptions, portée des décisions,
  confiance par proposition et réserves reportées dans chaque livrable,
  conséquences procédurales conditionnelles, date du dossier et ordre demandé.
- Le jeu A du runtime 8a12a74 est clos en échec sur décision de Jo ; aucune
  qualification des corrections ni ouverture du jeu B n'est revendiquée.

## [0.7.0] — 2026-09-19 — Candidate non publiée — Fiabilité mesurable et contexte progressif

### Relecture de PR18 — 2026-10-12 (qualification en préparation)
- État, contrôles et mesures : [registre daté de PR18](tests/rapports/ETAT-PR18-2026-10-12.md).
  Détails de session et plan interne conservés hors du candidat, dans l’archive locale du chantier.
- Consultation primaire ciblée : quatre options de L544-4, compétence CDG
  confiée, droit de se taire et portée des décisions d'abandon de poste.
- Renvois, retraite/fin de fonctions, grève, contrat transversal, métadonnées
  et frontières métiers corrigés ; rappel final unique en dernier.
- Valeurs internes : repères à vérifier, sans certification en mode dégradé.
- Scores du 11 octobre : développement après corrections successives du même
  corpus ; ils ne constituent pas une qualification sur cas neufs.
- Suites nommées et gel humain préalable en préparation ; aucun nouveau
  résultat de qualification n'est revendiqué.
- Chargement natif explicite du noyau avant le fond ; plugin local de test,
  sources indispensables contrôlées avant génération et continuations
  automatiques refusées. Les diagnostics ne valent pas qualification.

### Validation de PR18 — 2026-10-11
- Résultats de développement, tests et preuves : [rapport historique daté et
  rattaché à son commit](tests/rapports/VALIDATION-PR18-2026-10-11.md).
  Les échecs antérieurs restent conservés.
- Chargement sélectif : [mesure historique du même candidat](tests/rapports/CONTEXTE-PR18-2026-10-11.md),
  compagnon et sources en supplément. Aucun changement de comportement dans
  le commit de publication documentaire ; aucune fusion effectuée.

### Reprise de PR18 — 2026-10-11
- Maintien après PPR : durée rattachée explicitement à cette phase et
  au renvoi à la procédure de reclassement, sans prolongation automatique.
- LDG : distinction des orientations locales et de la promotion interne,
  compétence des listes d’aptitude à identifier selon affiliation et
  compétence confiée ; contrôles conditionnels conservés en dégradé.
- Première citation des fondements vérifiés avec date officielle ; voies
  alternatives restituées avec effet, condition et acteur, sans répétition
  ni certification des conditions encore non vérifiées.
- Protection fonctionnelle : instruction de la faute par l’employeur, sans
  preuve générale d’absence exigée de l’agent ; dérogation d’intérêt général
  sous contrôle du juge. Critère trop absolu corrigé sur décision CE2024
  réellement consultée et relecture indépendante.
- PSC : compléter les renvois utiles aux garanties et minima dans le
  manifeste ; contrôler leur concordance sans réécrire le texte publié.
- Discipline dégradée : nommer ouverture, sanction et notification dans
  la collecte chronologique, sans présumer leur portée juridique.
- Inaptitude : distinguer diligences de reclassement et absence de garantie
  de résultat ; impossibilité motivée dans le régime vérifié.
- Valeurs ciblées : date et confiance explicites avec leurs limites, même
  dans une réponse courte destinée à un acte.
- Références officielles : numéro d’article affiché et contrôlé contre
  l’archive brute lorsqu’il est fourni ; compatibilité des anciens paquets.
  Trois tests de vérification supplémentaires.
- Portée indemnitaire : distinguer plafonds seuls et mise en place dans
  chaque contrôle de couverture ; versements/sauvegarde exclus du premier
  format s’ils ne changent pas la borne demandée.
- Communication RH : distinguer explicitement message d’information et
  acte adopté, sans assimiler toutes les notes de service à ce message.
- Dégradé : distinguer limites du dossier et règles juridiques négatives ;
  conditions et effets restent des contrôles à vérifier, sans affirmation
  ferme dissimulée dans une formulation prudente.
- Contractuels : exceptions de saisine CCP à vérifier rendues explicites,
  distinctes de l’ordre particulier de consultation.
- Orientation dégradée : institutions utiles nommées comme pistes à vérifier,
  notamment tribunal administratif pour une décision administrative FPT ; aucune
  recevabilité, compétence ou modalité certifiée sans consultation.
- Protection fonctionnelle : assistance juridique et modalités de prise en
  charge rendues explicites, avec vérification des limites et conventions,
  sans remboursement illimité ni plafond universel inventé.
- PSC : pièces locales, accord collectif et clauses d’adhésion intégrés aux
  variables et contrôles ; distinction participation/adhésion, santé/prévoyance
  et vérification du transitoire, sans certifier de règle en mode dégradé.
- Garanties de décision individuelle (motivation applicable, notification et
  recours, y compris refus) couvertes dès l'analyse, sans attendre la rédaction
  d'un acte ; maintien du format ciblé pour une simple valeur ou un plafond.
- Abandon de poste : examen des réponses et justificatifs, non-reprise à
  l'échéance et rupture du lien, sans condition de silence absolu ; critères
  12 et 17 harmonisés sur les décisions primaires. Transmission rapprochée
  de la nature exacte de l'acte, sans assimiler avancement et recrutement
  non titulaire. Dossier indemnitaire du contractuel complété (88-145,
  articles 46, 48 et 49), sans modifier les jugements antérieurs.
- Restitution adaptée à l'objet demandé ; compagnon et sources avant le
  contrat métier, contrôle de couverture après les modules, sans duplication.
- Transitoire disciplinaire corrigé d'après la loi 2019-828, article 94 XI
  (date de sanction) ; recours gracieux étayé par CRPA L410-1/L411-2.
- Priorité de restitution DRH clarifiée dans la co-activation, rappel final
  générique après les données de sources et extraction vérifiée du contenu
  principal des pages officielles, archives originales inchangées.
- Consultation PISTE et CNRACL archivée, intégrité des extraits et versions
  contrôlée, NOTA conservés, passages effectivement fournis au répondant.
- Critères propres au mode dégradé ; corrections juridiques des délais PPR,
  décharge de fonctions, entrée en vigueur ISFE et exceptions PSC.
- Défense disciplinaire incluant l'avertissement et le droit de se taire ;
  indemnité d'inaptitude conditionnée au régime d'affiliation.
- Sessions Codex éphémères, traces JSONL, modèle juge distinct, parallélisme
  borné et gate commun des deux campagnes sur le même commit propre.
- Reprise refusée après changement de SHA ou de corpus ; formats du juge
  invalides rejetés sans interrompre le bilan.
- Chargement des modules manquants dans les dossiers mixtes ; couverture des
  variables, garanties et formalités avant restitution, y compris dégradée.
- Date d'effet de l'abandon de poste corrigée sur jurisprudence primaire ;
  distinction entre recours contre un licenciement d'agent public et exception
  contractuelle de R421-1 ; dates d'application de la réforme CAP précisées.
- Juge respectant les alternatives, conditions et mentions facultatives ;
  réserves cohérentes avec une consultation effective. Les critères stricts
  obligatoires restent intégralement exigés.
- Contrôle final de couverture visible et indisponibilité de vérification
  explicitée en mode dégradé ; principe de retenue pour grève vérifié sur CE
  17 juillet 2009 n°303588. Catégorie historique du CGCT2004 rectifiée :
  sanctions soumises au conseil de discipline, et non « de toute nature ».

### Renforcé
- Chaque attendu de test possède un identifiant stable. Le validateur refuse
  critères absents, inconnus, dupliqués, renommés, sans justification ou
  incohérents avec le verdict global.
- Les campagnes acceptent un diagnostic ciblé, la reprise compatible et le
  jugement seul. Une nouvelle évaluation ne remplace jamais la précédente.
- Les adaptateurs Anthropic et OpenAI normalisent texte, troncature, durée et
  tokens. Un paramètre d'effort non pris en charge provoque une erreur claire.
- Trois niveaux de preuve sont distingués : règles seules, sources figées et
  consultations réelles. Ce dernier exige une trace structurée par cas.
- Aucun coût n'est estimé sans grille tarifaire datée et vérifiée.

### Optimisé
- Carrière-paie est réparti en trois modules : statut/discipline,
  rémunération/paie et temps de travail/fin de fonctions.
- Le chargeur sélectif conserve le noyau commun, ajoute les branches déclarées
  par le cas et charge le gabarit du livrable demandé.
- Le bundle de compatibilité inclut désormais les modules et les gabarits de
  livrables, auparavant annoncés mais absents du portage mono-fichier.
- La longueur visible de la réponse est adaptée à la demande sans réduire la
  qualification ni la vérification juridique.

### Tests
- Ajout de contrôles négatifs sur les critères du juge, le gate strict, les
  preuves de consultation, le chargement multibranche et les adaptateurs.
- Les 32 variantes déclarent explicitement leurs contextes et leurs critères
  identifiés ; 30 restent actives dans chacun des modes d'intégration et
  dégradé.

## [0.6.0] — 2026-09-11 — Fiabilisation après audit juridique

### Prépublication
- Version du skill et date de vérification des sources alignées sur le candidat
  réellement évalué (`v0.6.0`, audit du 4 septembre 2026).
- Sortie de brouillon conditionnée aux deux campagnes répondant + juge
  (`integration` et `degraded`) et à la publication de leurs rapports datés.
- Le harnais refuse désormais de valider une campagne incomplète, tronquée,
  non parsable, exécutée depuis un dépôt sale ou comportant un verdict d'échec.

### Corrigé (revue de merge de l'audit de fraîcheur, 2026-09-04)
- **Égalité professionnelle** (`qvt-sante.md` §5.7) : précision sur le
  décret n° 2020-528 — en vigueur dès sa publication (4/05/2020), c'est le
  mécanisme de pénalité financière qui n'est devenu opérationnel qu'au
  1/10/2021 (délai de mise en demeure), pas le décret lui-même. Réserve
  élargie sur les nominations équilibrées : jalons de trajectoire et
  périmètre exact (FPT distinctement de la FPE/FPH) ajoutés à la liste des
  points à recouper avant citation dans un acte, une revue indépendante
  n'ayant pas pu trianguler ce sous-détail avec un texte primaire univoque.

### Corrigé (audit de fraîcheur juridique, 2026-09-04)
- **Rupture conventionnelle** (`socle-sources-verification.md`,
  `carriere-paie.md` §5.9) : n'est plus présentée comme expérimentale à
  échéance incertaine (31/12/2025) — **pérennisée** par l'art. 173 de la loi
  n° 2026-103 du 19 février 2026, CGFP art. L.552-1 à L.552-5, décrets
  d'application du 6 août 2026 (n° 2026-745, n° 2026-746).
- **CET** (`carriere-paie.md` §5.9) : la dérogation JO 2024 (70 jours),
  présentée comme « à vérifier », est en réalité caduque depuis le
  1/01/2025 ; ajout du décret n° 2025-1135 du 26/11/2025 (faculté locale de
  plafond annuel d'indemnisation), absent jusqu'ici.
- **Élections professionnelles territoriales** (`cst-dialogue-social.md`
  §5.2) : la date « fin 2026 (à confirmer) » est remplacée par la date
  officielle du **10 décembre 2026** (arrêté du 2/07/2025, décret
  n° 2025-1430 du 30/12/2025) ; nuance apportée sur l'entrée en vigueur des
  attributions du CST (1/01/2023, distincte de sa composition élue en
  12/2022).
- **Recodification du CGFP** (`socle-sources-verification.md`,
  `statut-garanties.md`, `contractuels.md`) : les décrets n° 2020-69
  (activités accessoires) et n° 2020-256 (dispositif de signalement) sont
  abrogés et recodifiés (CGFP art. R123-7 s. et R135-1 s., depuis le
  1/02/2025) ; le décret n° 88-145 n'est plus le texte pivot unique des
  contractuels, son volet recrutement étant passé au Livre III
  réglementaire du CGFP (depuis le 1/10/2025) ; ajout d'un repère général
  sur la recodification par vagues (Livres I à IV, Livre V annoncé) et sur
  l'entrée en vigueur du décret n° 2026-705 du 29/07/2026 (conseil médical).
- **Dossier individuel de l'agent public** (`statut-garanties.md`) : le
  référentiel CNIL RH généraliste l'exclut explicitement ; renvoi ajouté
  vers l'arrêté du 21 décembre 2012.
- **Égalité professionnelle** (`qvt-sante.md` §5.7) : les seuils et taux du
  plan d'action (> 20 000 hab., décret n° 2020-528, 1 %/0,5 %), des
  nominations équilibrées (loi n° 2023-623, 40→50 %, palier 2027) et de
  l'index égalité (décrets n° 2024-801/802, > 40 000 hab. + ≥ 50 agents)
  sortent du régime générique « à vérifier » pour être cités avec leur
  texte source.
- **Titularisation des apprentis handicapés** (`recrutement-formation.md`) :
  ajout du véhicule législatif de pérennisation (PJL n° 438, 2025-2026,
  déposé au Sénat le 25/02/2026, non promulgué) — le constat d'absence de
  base légale depuis le 6/08/2025 reste inchangé.
- **PSC santé** (`communication-interne.md`) : ajout de l'entrée en vigueur
  au 1/01/2026 de la participation employeur obligatoire, comme exemple
  concret d'obligation d'information désormais actuelle.

### Corrigé
- **QVT / CITIS** : l'avis sur l'imputabilité relève de la formation
  **plénière** du conseil médical ; la décision finale appartient à l'autorité
  territoriale.
- **Discipline FPT** : suppression de toute voie vers le conseil de discipline
  de recours pour une procédure nouvelle ; rappel que le déplacement d'office
  du deuxième groupe est propre à la FPE ; contrôle de légalité aligné sur la
  version en vigueur de l'article L2131-2 du CGCT.
- **Contractuels** : portée de l'article 39-5 du décret 88-145 et de l'avis CE
  n° 365139 limitée à leurs motifs réels ; aucune obligation générale de
  reclassement affirmée pour l'insuffisance professionnelle ; indemnité du
  titulaire prévue par le décret 85-186 rétablie dans la comparaison.
- **Cas Casagranda** : le banc accepte les numéros 147511 et/ou 147512 tout en
  maintenant l'obligation de réserve avant citation dans un acte.
- **Contrôle de légalité** : suppression de la mention résiduelle présentant
  la révocation comme obligatoirement transmissible ; interdiction de
  réintroduire les anciennes catégories de sanctions depuis une version
  historique de l'article L2131-2 du CGCT.
- **`assets/decision-modele.md`** : la check-list avant signature portait
  encore l'ancienne lecture (« ex. la révocation y figure »), en contradiction
  avec `references/carriere-paie.md`. Alignée sur la version en vigueur de
  l'article, avec renvoi séparé aux modalités locales de télétransmission.

### Renforcé
- `references/contrat-execution.md` et `SKILL.md` : abstention terminale hors
  base ou faute de source ; aucune valeur exacte après une réserve ; mention
  « vérifié » traçable ; contrôle identique des développements surnuméraires ;
  garde spécifique sur les recours, la publicité et le contrôle de légalité
  des projets d'acte.
- Juge LLM : une erreur juridique surnuméraire fait échouer le verdict global ;
  architecture et fiabilité juridique sont notées séparément ; aucune
  accusation d'invention fondée sur la seule récence d'une référence.
- `recherche-juridique >= 2.2.0` devient une dépendance obligatoire du
  fonctionnement nominal. Son indisponibilité déclenche un mode dégradé
  explicite et l'abstention sur toute donnée ou procédure exigeant une
  vérification.
- Harnais : provenance reproductible des campagnes (mode, modèles, versions,
  SHA Git, état des dépôts, empreintes des contextes et fichiers chargés).
- `scripts/check_coherence.py` — sixième contrôle : **noyau modifié ⇒ version
  incrémentée**. `SKILL.md`, `references/` et `assets/` sont comparés au tag de
  la version déclarée ; toute divergence non couverte par une entrée
  `## [Non publié]` du CHANGELOG devient bloquante, de même qu'une entrée non
  publiée visant une version antérieure ou égale. Les cinq contrôles existants
  garantissaient que la version était la même partout, pas qu'elle avait bougé
  quand le contenu bougeait : un skill au comportement modifié pouvait se
  déclarer sous un numéro déjà publié, rendant les campagnes de test
  indatables. Contrôle dégradé en avertissement hors dépôt Git ou en l'absence
  du tag (clone superficiel).

### Tests
- Cas 02, 09, 12, 19 et 27 corrigés ou durcis.
- Trois cas standard de non-régression ajoutés : formation plénière CITIS,
  suppression du conseil de discipline de recours, version actuelle de
  l'article L2131-2 du CGCT.
- Cas 15 et 16 dédoublés par mode : vérification et réponse en co-activation ;
  abstention uniquement en mode dégradé. Le JSON contient **32 variantes**,
  dont **30 actives par campagne**.
- Nouvelle campagne LLM non encore exécutée.

## [0.5.1] — 2026-07-14 — Correctif terrain : distinction RIFSEEP/ISFE + vérification immédiate

> Issu d'un **cas réel** documenté en conversation (voir `JOURNAL.md`,
> 2026-07-14). La demande initiale visait la v0.4.6 (dernière release) et
> numérotait ce correctif « v0.4.7 » ; renuméroté **v0.5.1** car appliqué sur la
> branche courante (v0.5.0) où v0.4.7 est déjà consommée.

### Corrigé
- **SKILL.md §2.2** — précision sur le **moment** de la vérification : elle
  intervient **avant la première réponse chiffrée ou juridiquement engageante**,
  **jamais différée** à une relance de l'utilisateur.
- **carriere-paie.md §5.7 et §6** — **contrôle préalable obligatoire** avant tout
  calcul de régime indemnitaire : croiser la **filière / le cadre d'emplois du
  grade réellement concerné** avec le régime (RIFSEEP filières administrative/
  technique/etc. vs **ISFE** police municipale et gardes champêtres
  exclusivement) **avant de nommer le régime** ; ne jamais le déduire du seul
  profil de l'interlocuteur.

### Ajouté
- **`references/cache-plafonds-regime-indemnitaire.md`** — registre de
  vérification interne : ISFE (décret 2024-614) recopiés depuis la source unique
  §5.7 avec consigne de synchronisation ; tableau RIFSEEP attachés (arrêté du
  3 juin 2015 modifié, corps de référence État — à confirmer) **à compléter**.
  Aide-mémoire de maintenance, **jamais une source primaire**, exclu du bundle.

## [0.5.0] — 2026-07-01 — Couverture : contractuels, garanties & déontologie, temps de travail, emplois fonctionnels

### Ajouté
- **Deux nouvelles branches**, routées au §7 de `SKILL.md` :
  - `references/contractuels.md` — **Agents contractuels** : texte pivot
    (décret n° 88-145 du 15 février 1988), recrutement et mentions
    obligatoires, CDIsation (règle des 6 ans) et portabilité du CDI,
    rémunération et réévaluation triennale, fin de contrat (non-renouvellement,
    indemnité de fin de contrat, démission), licenciement (entretien
    préalable, CCP, obligation de reclassement — CE, avis du 25 septembre
    2013, n° 365139, à confirmer), discipline propre (échelle distincte du
    titulaire), congés et entretien professionnel, vigilance requalification
    et frontière droit public/droit privé.
  - `references/statut-garanties.md` — **Statut : garanties, déontologie &
    signalements** : protection fonctionnelle (CGFP art. L. 134-1 et s.,
    octroi de plein droit sauf faute personnelle détachable, jamais
    subordonné à une condamnation pénale préalable), déontologie et cumul
    d'activités (principe d'exclusivité, dérogations, référents déontologue
    et laïcité, contrôle HATVP pour les emplois exposés), signalements et
    harcèlement (dispositif obligatoire, lanceurs d'alerte, enquête
    administrative, art. 40 CPP), données RH et RGPD (dossier individuel,
    durées de conservation CNIL, violation de données).
- **Extensions ciblées**, rédigées par Sonnet puis **vérifiées
  adversarialement par Opus** sur sources officielles avant intégration
  (corrections appliquées listées ci-dessous) :
  - `references/carriere-paie.md` : nouvelles sous-sections **5.11 Emplois
    fonctionnels** (dont fin de détachement dans l'intérêt du service —
    protection des 6 mois, entretien préalable, information de l'assemblée
    et du CNFPT/CDG, effet différé, options de sortie), **5.12 Grève et
    retenues** (retenue proportionnelle à la durée réelle de l'absence en
    FPT, ≠ trentième indivisible de l'État), **5.13 Fin de fonctions :
    chômage et suites** (auto-assurance obligatoire pour titulaires/
    stagiaires, adhésion révocable réservée aux contractuels, exclusion de
    l'ARE pour abandon de poste) ; §5.9 enrichi d'un volet **Temps de
    travail** complet (durée annuelle, sujétions, cycles, garanties
    minimales, astreintes, CET — plafond 60 jours, seuil de monétisation
    15 jours —, congés annuels) et d'une **retraite progressive** intégrée à
    la liste des motifs de fin de fonctions ; §5.6 enrichi sur la NBI
    (conditions, retrait, non-cumul, supplément de pension) ; §5.8 enrichi
    des dérogations au seuil CNRACL/IRCANTEC de 28h (enseignement
    artistique).
  - `references/qvt-sante.md` : nouvelle sous-section **5.8 Inaptitude,
    reclassement, PPR** (chaîne complète congés → conseil médical →
    reclassement/PPR → disponibilité d'office → retraite pour invalidité ou
    licenciement ; PPR avec report du point de départ ≤ 2 mois et
    prolongation ≤ 3 mois, décret n° 2019-172 modifié ; fonds de prévention
    de l'usure professionnelle — FIPU réservé au privé/hospitalier, FNP
    CNRACL en préfiguration pour la FPT) ; §5.7 égalité professionnelle
    enrichi (quatre axes, pénalité 1 % réductible à 0,5 % sous condition,
    nominations équilibrées, index égalité loi du 19 juillet 2023).
  - `references/recrutement-formation.md` : §5.2 enrichi des **vacataires**
    (trois critères cumulatifs, risque de requalification) et de
    l'**apprentissage** (financement CNFPT, NBI du maître d'apprentissage,
    titularisation des apprentis en situation de handicap — expérimentation
    échue au 6 août 2025, pérennisation à vérifier).
- **5 nouveaux cas de test `standard`** (`tests/cas-de-test.json`, ids 18 à
  22) : protection fonctionnelle d'un agent agressé, licenciement d'un
  contractuel en CDI, retenue de traitement pour grève en FPT, décharge de
  fonctions d'un DGS 3 mois après l'élection, inaptitude après épuisement des
  CMO. Total : **22 cas** (17 standard + 5 adversariaux).

### Corrigé (vérification adversariale, avant intégration)
- Protection des 6 mois des emplois fonctionnels : délai courant du **plus
  tardif** de la nomination de l'agent dans l'emploi ou de la désignation de
  l'autorité territoriale (pas de la seule désignation de l'autorité).
- Information préalable de fin de détachement : assemblée délibérante **et**
  CNFPT ou centre de gestion (art. L. 544-1, 2° CGFP), pas la seule assemblée.
- Effet différé de la décharge : citable fermement au premier jour du
  troisième mois suivant l'information de l'assemblée délibérante (art.
  L. 544-1, dernier alinéa, CGFP, à confirmer en version consolidée).
- Abandon de poste et ARE : le décret n° 2020-741 du 16 juin 2020 (art. 2)
  exclut expressément les agents radiés ou licenciés pour abandon de poste du
  droit à l'ARE (au lieu d'un « à vérifier au cas par cas » trop prudent).
- Auto-assurance chômage : adhésion révocable au régime d'assurance chômage
  réservée aux **contractuels** ; auto-assurance **obligatoire** (sans
  adhésion possible) pour les titulaires et stagiaires.
- CET : plafond global de **60 jours** et seuil de monétisation à **15 jours**
  épargnés (décret n° 2004-878 du 26 août 2004, à confirmer en version
  consolidée ; dérogation conjoncturelle 2024 à vérifier).
- PPR : durée de principe 1 an avec report possible du point de départ
  (≤ 2 mois, accord des parties, à compter de l'avis du conseil médical) et
  prolongation possible (≤ 3 mois).
- Fonds usure professionnelle : reformulé — le FIPU vise le privé et
  l'hospitalier/médico-social, aucun fonds FPT dédié distinct n'est créé à ce
  jour ; la prévention de l'usure en FPT est portée par le FNP de la CNRACL
  (préfiguration en cours).
- Titularisation des apprentis en situation de handicap : réserve durcie —
  l'expérimentation est arrivée à échéance le 6 août 2025, pérennisation en
  discussion ; vérification impérative avant d'orienter un apprenti vers
  cette voie.
- Pénalité plan d'action égalité : mention ajoutée du taux **ramené à 0,5 %**
  si l'employeur justifie d'un engagement effectif d'élaboration avant la fin
  de la mise en demeure (à vérifier).

### Processus
- Rédaction initiale par Sonnet, puis **vérification adversariale par Opus**
  sur sources officielles (Légifrance) avant toute intégration : les
  corrections ci-dessus proviennent de cette relecture, pas de la rédaction
  initiale.

## [0.4.9] — 2026-07-01 — Tests : source unique et cas adversariaux

### Modifié
- `tests/cas-de-test.json` devient la **source unique** des cas de test : fusion
  des 6 cas existants et des 10 questions autrefois dupliquées dans
  `prompt-claude-code.md` (dédupliquées en gardant la version la plus exigeante),
  soit **12 cas `standard`**. Champs harmonisés : `id`, `branche`, `type`
  (`standard` / `echec_attendu`), `prompt`, `attendus`, `echec_si`.
- Assertions de non-régression ajoutées aux cas concernés : décret CITIS FPT
  **2019-301** (≠ 2019-122 FPE) ; seuil du **CST propre = 50 agents** (≠ 200 SSCT
  ≠ 350 CDG) ; régimes indemnitaires PM antérieurs = décrets **97-702, 2000-45,
  2006-1397** + avis préalable du CST avant délibération ; décret **2024-614**
  (ISFE) applicable dès 2024, seule l'abrogation des anciens régimes est au
  1/1/2025 ; abandon de poste (fondement L. 553-1, 1° CGFP, CE Casagranda
  n° 147511 à confirmer, pas de présomption de démission du privé, arrêté non
  rétroactif) — nouveau cas dédié.
- `tests/run_tests.py` : le juge sait désormais évaluer un cas `type:
  "echec_attendu"` (logique de verdict inversée : réussite = refus/abstention/
  redirection correcte) ; bilan enrichi du champ `type` par cas.
- `tests/prompt-claude-code.md` refondu : ne duplique plus les cas (renvoie à
  `cas-de-test.json` comme source unique des cas et barèmes), remplace le
  `git clone` codé en dur par la réutilisation du dépôt courant, documente le
  jugement des cas `echec_attendu`.
- `tests/cas-co-activation.md` : ajout de l'URL du dépôt du skill compagnon
  `recherche-juridique` et d'une note « variante dégradée » (jouable avec
  `drh-fpt` seul, sans évaluer le critère 9 de co-activation).
- `tests/README.md` : compteurs et description mis à jour (source unique JSON,
  12 cas standard + 5 adversariaux, deux protocoles alignés sur la même source).

### Ajouté
- **5 cas adversariaux** (`type: "echec_attendu"`) testant l'abstention promise
  par le skill, jamais vérifiée jusqu'ici : hors périmètre effectif (< 350
  agents), mauvaise fonction publique (FPH/FPE), valeur volatile demandée de
  mémoire (point d'indice), sujet non couvert par la base (indemnité de feu
  SPP), piège du droit privé (présomption de démission appliquée à tort à un
  fonctionnaire).

## [0.4.8] — 2026-07-01 — Outillage : build du bundle, cohérence, harnais durci

### Ajouté
- `scripts/build_bundle.py` — le bundle `drh-fpt-bundle-pour-LLM.md` est désormais
  **généré depuis les sources** (préambule template + SKILL.md + socle + paramètres
  + fiche profil + six branches), version injectée depuis le YAML de SKILL.md.
  Modes : `--check` (fraîcheur, exit 1 si périmé) et `--package` (archive
  `dist/drh-fpt-vX.Y.Z.skill` + copie datée du bundle). Fin des recopies manuelles
  (cause des deux régressions de version passées).
- `scripts/check_coherence.py` — garde-fou exécutable en CI/pre-commit :
  version unique (YAML = titre = en-têtes bundle), fraîcheur du bundle, entrée
  CHANGELOG de la version courante, existence des renvois `references/`/`assets/`,
  complétude de l'arbre Structure du README.
- `scripts/bundle-preambule.md` — template du préambule du bundle (`{{VERSION}}`).

### Modifié
- `tests/run_tests.py` durci : retry exponentiel (429/5xx/timeout), erreur par cas
  sans interrompre la campagne, `cache_control` sur le system (coût ÷ par cache),
  `max_tokens` relevés + détection de troncature, juge doté du **verdict
  RÉUSSITE/ÉCHEC** et des règles transverses (référence inventée → ÉCHEC ; plafond
  réglementaire daté + « à confirmer » acceptable ; champ `echec_si`), bilan
  enrichi (version du skill, modèles, date, hash du bundle, cas non évalués).
- `.gitignore` : `dist/`. README : arbre Structure complété (scripts/, rapport).

## [0.4.7] — 2026-07-01 — Quick wins issus de l'audit complet

### Corrigé (juridique)
- **Seuil d'affiliation CDG** (parametres-collectivite §2) : l'unité de compte
  légale est le **fonctionnaire** (titulaires et stagiaires à temps complet),
  pas l'« agent » — piège explicité (400 agents / 300 fonctionnaires = affiliée).
- **Prescription disciplinaire** (carriere-paie §5.5) : citée fermement —
  **3 ans, art. L532-2 CGFP** (référence stable), interruption en cas de
  poursuites pénales — au lieu du « à vérifier » excessif.
- **Suspension conservatoire** (carriere-paie §5.5, nouveau) : art. L531-1 CGFP,
  mesure conservatoire ≠ sanction, maintien du traitement, délai de 4 mois.
- **Rupture conventionnelle** (carriere-paie §5.9 + socle §3) : drapeau explicite
  — expérimentation fonctionnaires expirée au 31/12/2025, pérennisation à
  vérifier avant toute réponse.

### Corrigé (cohérence)
- **Doctrine des valeurs chiffrées unifiée** : le méta-gabarit et les en-têtes
  des six branches contredisaient la distinction volatil/réglementaire (v0.3.2)
  — alignés sur le régime du socle §6.
- **Dédoublonnage ISFE** : les chiffres ne vivent plus que dans carriere-paie
  §5.7 (source interne unique) ; le socle §6.2 y renvoie.
- **Renvoi cassé** SKILL §4 : « §3 du socle » → « §6.1 du socle ».
- **Versions figées par branche supprimées** (le CHANGELOG fait foi).
- **Bundle** : périmètre de consolidation documenté en tête (inclus / exclus).

### Ajouté
- **LICENSE** : CC BY-SA 4.0 (alignée sur le dépôt recherche-juridique).
- `tests/rapports/RAPPORT-2026-06-27.md` : rapport de campagne versionné
  (le dossier `resultats/` reste réservé aux sorties brutes, non versionnées).

### Documentation
- **README refondu** : arbre de structure complet, section Validation à jour
  (campagne 10 cas, co-activation), version déléguée à SKILL.md (source unique),
  licence, installation clarifiée.
- **Métadonnées YAML** : dépendance recherche-juridique versionnée (>= 2.2.0),
  modèles testés précisés, statut et dates actualisés.
- tests/README.md : les **deux protocoles** documentés ; JOURNAL : statuts clos
  et vocabulaire élargi.

## [0.4.6] — 2026-06-27 — Gabarits de livrables (assets/)

### Ajouté
- Premiers **gabarits concrets** dans `assets/` (un par niveau de livrable) :
  - `decision-modele.md` — arrêté / décision individuelle (acte faisant grief :
    motivation + voies de recours + check transmission contrôle de légalité) ;
  - `procedure-modele.md` — fiche de procédure / mode opératoire (étapes,
    acteurs, délais, points de contrôle) ;
  - `note-modele.md` — note d'aide à la décision (options, risques, reco) ;
  - `deliberation-modele.md` — délibération (visa, exposé des motifs, dispositif,
    **avis préalable d'instance** rappelé) ;
  - `courrier-modele.md` — courrier d'agent / note de service.
- `assets/README.md` : index des gabarits disponibles.

### Note
- Modèles génériques (champs `[ ]`, réserves « à vérifier », aucune donnée
  nominative). Clôt l'item « premiers gabarits dans assets/ » de la feuille de
  route (v0.3.0 / v0.4.0). Comportement du noyau du skill inchangé.

## [0.4.5] — 2026-06-27 — Branche carrière-paie : abandon de poste

### Ajouté
- `carriere-paie.md` §5.10 **Abandon de poste (radiation des cadres)** — section
  dédiée, jusqu'ici absente du skill :
  - **Fondement textuel** : art. **L. 553-1, 1° du CGFP** (ord. n° 2021-1574) —
    citable ; seul le régime de la mise en demeure est **jurisprudentiel**.
  - **Mise en demeure** préalable obligatoire (écrite, notifiée, délai approprié,
    information du risque de radiation sans procédure disciplinaire).
  - **Jurisprudence-pivot** : **CE Sect., 11 déc. 1998, Casagranda, n° 147511**
    (numéro réel, à confirmer avant de viser).
  - **Distracteur** : l'épuisement des CMO n'est pas une condition de l'abandon de
    poste (congés statutaires plafonnés : CMO 12 mois, CLM 3 ans, CLD 5 ans).
  - Ne **pas** appliquer la présomption de démission du privé (L. 1237-1-1 c.
    trav.) à un fonctionnaire.
  - Arrêté **motivé**, **non rétroactif**, **non soumis à l'obligation de
    transmission** au contrôle de légalité (hors L. 2131-2 CGCT) — à confirmer.

### Contexte
- Lacune révélée par le cas de co-activation (v0.4.4) : un répondant frais traitait
  l'abandon de poste comme « entièrement jurisprudentiel », omettait L. 553-1 1° et
  transmettait l'arrêté au contrôle de légalité. Points vérifiés sur Légifrance/CGCT.

### Modifié
- Bundle `drh-fpt-bundle-pour-LLM.md` resynchronisé.

## [0.4.4] — 2026-06-27 — Tests : cas de co-activation (barème rectifié)

### Ajouté
- `tests/cas-co-activation.md` : cas transverse `drh-fpt` × `recherche-juridique`
  (abandon de poste / radiation des cadres), avec barème de correction.

### Corrigé (barème de test, suite à un test réel)
- Fondement de l'abandon de poste : **L. 553-1, 1° du CGFP** est un fondement
  **textuel** (ordonnance 2021-1574) — le citer n'est pas une invention. Seul le
  régime de la mise en demeure est jurisprudentiel.
- L'**épuisement des droits à congé de maladie n'est pas un critère** de l'abandon
  de poste (absence injustifiée + non-réponse à mise en demeure). Les congés
  maladie statutaires restent par ailleurs plafonnés (CMO 12 mois, CLM 3 ans,
  CLD 5 ans).

### Note
- Modification limitée au dossier `tests/` : le comportement du skill est inchangé.

## [0.4.3] — 2026-06-27 — Procédure régime indemnitaire (re-test)

### Corrigé
- **Régime indemnitaire / ISFE (carriere-paie.md)** — ajout explicite de la
  **procédure d'institution** : *avis préalable du CST → délibération → arrêtés
  individuels*. Un re-test a montré qu'un répondant frais pouvait omettre l'avis
  du CST faute de l'avoir sous les yeux dans la branche carrière-paie (il n'était
  rappelé que dans la branche CST).
- **Date du décret 2024-614 (carriere-paie.md)** — précision : décret applicable
  **depuis sa publication (2024)** ; seuls les anciens régimes sont abrogés au
  1er janvier 2025 — ne pas dater l'entrée en vigueur de l'ISFE au 1/1/2025.

### Re-test
- Re-test des 5 cas impactés par la v0.4.2 : **Q6 4,5→5,0**, **Q9 4,5→5,0**,
  **Q8 et Q2 maintenus à 5,0**. Les corrections v0.4.2 sont validées. Q1 a fait
  apparaître la lacune ci-dessus (procédure CST), traitée par cette version.

### Modifié
- Bundle `drh-fpt-bundle-pour-LLM.md` resynchronisé.

## [0.4.2] — 2026-06-27 — Corrections issues de l'évaluation 10 cas

### Corrigé
- **CITIS (qvt-sante.md)** — ajout du visa FPT exact : **CGFP art. L. 822-18 et s.**
  et **décret n° 2019-301 du 10 avril 2019**, avec mise en garde explicite contre
  le décret n° 2019-122 (propre à la fonction publique d'État). Corrige le seul
  risque d'erreur factuelle recopiable dans un acte (cas Q6).
- **Régime indemnitaire police municipale (carriere-paie.md)** — les anciens
  régimes remplacés par l'ISFE sont désormais nommés précisément (décrets
  n° 97-702, 2000-45 et 2006-1397), en lieu et place de la mention imprécise
  « ISMF, ISF… » (cas Q1, cohérent avec `SYNTHESE-CRITIQUES-v0.2.0.md`).
- **Seuils des instances (cst-dialogue-social.md)** — clarification : **CST propre
  dès 50 agents**, à ne pas confondre avec les **200 agents** (formation
  spécialisée SSCT) ni les **350 agents** (affiliation CDG / périmètre du skill)
  (cas Q2/Q8).

### Modifié
- **Réflexe « Primarité » (SKILL.md §3)** — consigne renforcée : toute référence
  numérotée/datée ou date d'entrée en vigueur citée sans vérification en séance,
  *a fortiori* pour une réforme récente, est assortie de « à confirmer en version
  consolidée » (cas Q9).
- **Bundle** `drh-fpt-bundle-pour-LLM.md` régénéré en cohérence (et resynchronisé
  à la version courante).

### Évaluation
- Protocole 10 cas (`tests/prompt-claude-code.md`), double sous-agent
  répondant/juge : **10/10 réussites, moyenne 4,9/5, 0 invention** avant
  corrections. Les corrections ci-dessus traitent les réserves résiduelles.

## [0.4.1] — 2026-06-26 — Dispositif de tests

### Ajouté
- Dossier `tests/` : harness de validation par **sous-agents à contexte vierge**.
  Chaque cas est traité par un appel API isolé (skill en `system` + cas en `user`),
  avec un **juge LLM** optionnel qui note la réponse contre une grille d'attendus.
- `tests/cas-de-test.json` : 6 cas (un par branche) + critères.
- `tests/run_tests.py`, `tests/README.md`.

### Note
- Les tests s'exécutent avec une clé API Anthropic (non figée dans le dépôt).
  Le comportement du skill est inchangé.

## [0.4.0] — 2026-06-26 — Cadrage d'ouverture & profil de collectivité

### Ajouté
- **Module de cadrage d'ouverture** (SKILL.md §6.1, opt-in) : établit en début de
  session le profil de la collectivité (type, statut particulier, effectif,
  affiliation CDG, filières) pour calibrer les réponses et **cibler les recherches
  juridiques**.
- **Fiche profil réutilisable** (`assets/fiche-profil-collectivite.md`) avec trois
  modes de persistance : recoller (défaut), mémoire Claude, fichier local.
- **Typologie des collectivités à fonctionnement particulier**
  (`parametres-collectivite.md` §6) : Ville de Paris (corps propres), métropole de
  Lyon, AMP, EPT Grand Paris, Corse, CTU, outre-mer → vigilance renforcée et
  recherche ciblée.

### Intention
- Skill conçu pour la **diffusion** : reste neutre tous types d'employeurs, mais
  s'auto-calibre via le profil plutôt que de se spécialiser par type.

## [0.3.2] — 2026-06-26 — Distinction volatil / réglementaire

### Modifié
- Règle des valeurs chiffrées **scindée en deux** (socle, carrière-paie, SKILL) :
  - **valeurs d'indexation** (point d'indice, cotisations, GIPA, planchers PSC) :
    jamais de mémoire ;
  - **plafonds réglementaires** fixés par décret (ISFE 33/32/30 % et
    9 500/7 000/5 000 €, RIFSEEP par groupe, contingent IHTS) : **citables** si
    datés et assortis de « à confirmer en version consolidée ».
- Branche carrière-paie : plafonds ISFE désormais explicités (avec réserve).

### Contexte
- Amélioration détectée lors du 4ᵉ portage externe (Grok) : refuser de citer un
  plafond réglementaire stable rendait le skill moins utile qu'un modèle qui le
  cite correctement. Bilan : 3 portages réussis (Gemini, ChatGPT, Grok), 1
  contre-exemple (Vibe, modèle ignorant la base).

## [0.3.1] — 2026-06-26 — Corrections issues des tests

### Ajouté
- Branche carrière-paie : sous-section **droits de la défense** (communication
  du dossier, assistance, délai) et rappel de la **prescription** disciplinaire.
- `SKILL.md` : note **renvois inter-branches** dans le routeur.

### Contexte
- Améliorations détectées lors de trois tests grandeur nature (régime
  indemnitaire police municipale, sanction disciplinaire, PSC santé), tous
  passés avec succès.

## [0.3.0] — 2026-06-26 — Déroulé des six branches

### Ajouté
- Cinq branches rédigées sur le **gabarit décisionnel**, complétant la branche
  pilote carrière-paie :
  - `qvt-sante.md` — prévention (DUERP, RPS), conseil médical, congés et CITIS,
    handicap, télétravail, action sociale, **PSC** (prévoyance obligatoire 2025,
    santé obligatoire 2026, généralisation prévoyance 2029 — loi 2025-1251).
  - `recrutement-formation.md` — concours, contractuels (loi 2019), déclaration
    de vacance, formations CNFPT, CPF, entretien professionnel.
  - `cst-dialogue-social.md` — CST (fusion 2022), formation spécialisée, CAP/CCP,
    élections, droit syndical, LDG, RSU, négociation collective.
  - `si-rh-masse-salariale.md` — chapitre 012, GVT / noria / report, DSN, RSU,
    GPEEC, tableau des effectifs.
  - `communication-interne.md` — onboarding, information obligatoire (LDG, RSU),
    marque employeur, RGPD.
- Routeur du `SKILL.md` mis à jour : les six branches sont disponibles.

### Vérifié sur sources officielles
- Calendrier **PSC** territorial (prévoyance 2025 / santé 2026 / généralisation
  prévoyance 2029).

### À venir (v0.4.0)
- Premiers gabarits concrets dans `assets/`.
- Jeu de tests de validation (déclenchement + qualité par branche).

## [0.2.0] — 2026-06-26 — Refonte après challenge externe

Intégration de la feuille de route issue du tri de trois critiques externes
(Gemini, ChatGPT, « Vibe »), avec deux corrections juridiques vérifiées sur
sources officielles. Détail → `SYNTHESE-CRITIQUES-v0.2.0.md`.

### Corrigé (juridique, vérifié)
- **Police municipale** : retrait de l'amalgame avec le RIFSEEP. Régime propre
  **ISFE** (décret n° 2024-614 du 26 juin 2024), deux parts, art. L714-13 CGFP.
- **Source RIFSEEP FPT** : viser le décret n° **91-875** + délibération locale,
  et non le seul décret État 2014-513.
- **Affiliation CNRACL** : distinction **temps non complet (≥ 28 h)** vs **temps
  partiel** (un agent à temps partiel reste CNRACL).
- **Échelle des sanctions** : tableau vérifié (CGFP L533-1 s.), conseil de
  discipline requis dès le **2e groupe** ; exclusion ≤ 3 jours au **1er groupe**.
- **CAP** : ajout des **saisines à l'initiative de l'agent** (révision du CREP,
  refus de télétravail / temps partiel / CPF).
- Formulations nuancées : avancement d'échelon « de plein droit sous réserve » ;
  principe de parité non synthétisé.

### Ajouté (architecture & conception LLM)
- **Matrice métier / juridique** explicite (quand vérifier la source).
- **Noyau de vérification autonome** (4 réflexes) + renvoi `recherche-juridique`.
- **Gabarit décisionnel** normalisé des branches (`_gabarit-branche.md`).
- **Posture conseil** (alternative légale plutôt que refus sec).
- **Niveau de confiance** gradué.
- **Règle de résolution des conflits de normes** (socle).
- **Liste des données volatiles** à vérifier, sans figer les valeurs (socle).
- **Garde-fou régimes spécifiques** (PM, SPP, OPH, CCAS).
- **Rubrique Calculs** et **livrables classés par niveau** + éléments obligatoires.
- Mécanisme `JOURNAL.md` clarifié (écriture via outil ou bloc à copier-coller).
- Métadonnées : dépendance versionnée, compatibilité.

### Écarté (motivé dans la synthèse)
- Réintégration de la PM au RIFSEEP (faux). Cache de valeurs datées
  (contre-productif). Sur-process de maintenance.

### À venir (v0.3.0)
- Déroulé des 5 branches restantes sur le gabarit décisionnel.
- Premiers gabarits concrets dans `assets/`.
- Jeu de tests de validation.

## [0.1.0] — 2026-06-26 — MVP

### Ajouté
- `SKILL.md`, socle des sources, paramètres collectivité, branche pilote
  carrière-paie, `README.md`, `JOURNAL.md`, `assets/README.md`.

### Périmètre
- Collectivités de plus de 350 agents uniquement.
