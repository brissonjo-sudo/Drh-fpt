# drh-fpt — Skill DRH Fonction Publique Territoriale

Skill d'expertise en gestion des ressources humaines de la
**fonction publique territoriale**, à la fois opérationnel et
juridiquement sourcé.

## Périmètre

> **Ce skill est conçu pour les collectivités territoriales de plus de
> 350 agents uniquement.**

À cette strate, la plupart des seuils planchers sont franchis (CST propre,
formation spécialisée à 200 agents, obligation d'emploi de travailleurs
handicapés, rapport social unique). Le skill répond donc directement sur
ces points, sans les conditionner.

Les collectivités de **moins de 350 agents** (rattachement obligatoire au
centre de gestion — seuil compté en **fonctionnaires** —, absence de
certaines instances propres, seuils spécifiques) **ne sont pas traitées**
par cette version.

## Posture

Hybride :

- **Opérationnel par défaut** — réponse rapide, orientée décision et
  livrable.
- **Vérifié sur déclencheur** — une **matrice métier/juridique** explicite
  indique quand vérifier la source (procédure, calcul, délai, condition
  d'accès, compétence d'instance, jurisprudence). Le skill embarque un filet de
  sécurité (primarité, date de référence, conflit de normes, abstention) et
  exige le skill `recherche-juridique` pour le fonctionnement nominal.

## Cadrage d'ouverture

À la première question d'une session, le skill peut établir (en option) le
**profil de la collectivité** — type, statut particulier, affiliation, filières —
pour calibrer ses réponses et cibler ses recherches. Profil réutilisable
(fiche à recoller, mémoire Claude, ou fichier local). Voir
`assets/fiche-profil-collectivite.md`.

## Couverture (huit branches de la DRH)

Les huit branches sont disponibles, toutes construites sur le même gabarit
décisionnel :

1. **Carrière & paie**
2. **QVT & santé**
3. **Recrutement & formation**
4. **CST & dialogue social**
5. **SI RH & masse salariale**
6. **Communication interne**
7. **Agents contractuels**
8. **Statut : garanties, déontologie & signalements**

## Structure

```
drh-fpt/
├── .github/
│   ├── auto-review.json                   Contrôles déterministes de confidentialité
│   ├── auto-review.md                     Consignes de relecture automatique
│   └── workflows/
│       ├── auto-review.yml                Déclenchement de la relecture des PR
│       └── validate.yml                   CI des contrôles déterministes
├── SKILL.md                              Cœur : routeur, posture, méthode
├── README.md                             Ce fichier
├── LICENSE                               EUPL 1.2 (texte anglais)
├── LICENCE.fr.txt                        EUPL 1.2 (texte français)
├── JOURNAL.md                            Journal des cas (apprentissage)
├── CHANGELOG.md                          Historique des versions
├── SYNTHESE-CRITIQUES-v0.2.0.md          Trace de décision (challenge externe)
├── drh-fpt-bundle-pour-LLM.md            Bundle mono-fichier (portage autres LLM)
├── copilot/
│   ├── README.md                         Guide de création de l'agent Microsoft 365 Copilot
│   ├── instructions.md                   Instructions de l'agent (≤ 8 000 caractères)
│   └── connaissances/                    Fiches .docx générées (non versionnées)
├── scripts/
│   ├── build_bundle.py                   Régénère le bundle depuis les sources (+ --check, --package)
│   ├── build_copilot.py                  Génère les fiches .docx de l'agent Copilot (+ --check)
│   ├── bundle-preambule.md               Gabarit du préambule du bundle (placeholder {{VERSION}})
│   ├── context_loader.py                 Charge le noyau, les branches et gabarits nécessaires
│   ├── measure_contexts.py               Compare la taille des contextes complet et ciblé
│   └── check_coherence.py                Vérifie version/bundle/CHANGELOG/renvois/arbre README
├── references/
│   ├── _gabarit-branche.md               Gabarit décisionnel des branches
│   ├── contrat-execution.md               Contrat d'exécution transversal testable
│   ├── socle-sources-verification.md     Sources FPT, conflits de normes, valeurs chiffrées
│   ├── parametres-collectivite.md        Variables +350 agents + garde-fous régimes spécifiques
│   ├── restitution-proportionnee.md      Profondeur juridique et longueur de réponse
│   ├── carriere-paie.md                  Routeur et contrôles communs carrière-paie
│   ├── carriere-paie/
│   │   ├── statut-discipline.md          Statut, carrière, instances et discipline
│   │   ├── remuneration-paie.md          Traitement, indemnités, cotisations et retraite
│   │   ├── temps-fin-fonctions.md        Temps, abandon, grève et fins de fonctions
│   │   └── mobilite.md                   Détachement, intégration, mutation, mise à disposition
│   ├── qvt-sante.md                      Branche QVT & santé
│   ├── recrutement-formation.md          Branche recrutement & formation
│   ├── cst-dialogue-social.md            Branche CST & dialogue social
│   ├── si-rh-masse-salariale.md          Branche SI RH & masse salariale
│   ├── communication-interne.md          Branche communication interne
│   ├── contractuels.md                   Branche agents contractuels
│   ├── statut-garanties.md               Branche statut : garanties, déontologie & signalements
│   ├── references-verifiees.md       Registre d'identifiants officiels (localisation, jamais preuve)
│   └── cache-plafonds-regime-indemnitaire.md  Registre de vérification des plafonds (maintenance, hors bundle)
├── assets/
│   ├── README.md                         Logique et index des gabarits
│   ├── fiche-profil-collectivite.md      Profil de collectivité (cadrage d'ouverture)
│   ├── decision-modele.md                Gabarit arrêté / décision individuelle
│   ├── procedure-modele.md               Gabarit fiche de procédure
│   ├── procedure-absence-constatee.md    Procédure absence constatée et service non fait
│   ├── note-modele.md                    Gabarit note d'aide à la décision
│   ├── note-cst-modele.md                Gabarit note au comité social territorial
│   ├── note-sanction-disciplinaire.md    Gabarit note sur le choix d'une sanction disciplinaire
│   ├── note-agents-enregistrements.md    Gabarit note aux agents sur les enregistrements au travail
│   ├── courrier-organisations-syndicales-modele.md  Gabarit réponse à une organisation syndicale
│   ├── deliberation-modele.md            Gabarit délibération
│   ├── preparation-rendez-vous-modele.md Gabarit préparation de rendez-vous à enjeu
│   └── courrier-modele.md                Gabarit courrier d'agent / note de service
└── tests/
    ├── README.md                         Dispositif de tests (deux protocoles)
    ├── cas-de-test.json                  Source unique (33 variantes, 31 actives par mode)
    ├── cas-donnees-publiques.json        Douze cas sur retours d'outil fictifs, hors suites, non joués
    ├── test_cas_donnees_publiques.py     Contrôle de ces cas
    ├── run_tests.py                      Point d'entrée du harnais
    ├── campaign.py                       Reprise, jugement, preuves et métriques
    ├── providers.py                      Adaptateurs Anthropic et OpenAI
    ├── claude_cli.py                     Claude Code OAuth, traces et confinement
    ├── native_runtime.py                 Projet natif limité au corpus du cas
    ├── suites.json                       Développement, régression ciblée, qualification A/B
    ├── suites.py                         Approbation, gel et consommation des jeux
    ├── qualification_control.py          Gel humain et abandon technique tracés
    ├── arbitration.py                    Score brut et décisions humaines séparées
    ├── sources-revue-pr18.json            Consultation primaire ciblée du 12 octobre
    ├── sources-regression-v1.json         Sources des 14 cas critiques (à consulter avant campagne)
    ├── evidence.schema.json              Schéma des traces de consultation
    ├── test_harness.py                   Tests déterministes du harnais
    ├── test_context_loader.py            Tests du chargement ciblé
    ├── test_providers.py                 Tests des adaptateurs sans réseau
    ├── test_native_read_proof.py         Contenus reçus, expansions et segments natifs
    ├── qualification/
    │   ├── DOSSIER-JO-PR18.md            Questions, barèmes, réserves et profils à approuver
    │   ├── NON-TRAITE-RELECTURE-2026-10-15.md  Réserves hors corrections de relecture
    │   ├── PROCEDURE-QUARANTAINE-CODEX.md  Procédure préparée, exécution soumise à accord
    │   ├── PROPOSITIONS-A10-B10-2026-10-15.md  Énoncés validés et provenance
    │   ├── RECONCILIATION-SOURCES-2026-10-15.md  Écarts documentaires et décisions T74
    │   ├── reconciliation-sources-2026-10-15.json  Registre des attendus, identifiants et preuves
    │   ├── FIN-RELECTURE-2026-10-16.md  Corrections ciblées et sources conservées à arbitrer
    │   ├── T75-PDF-CELEX-2026-10-16.md  Validation PDF et état des preuves primaires
    │   ├── T79-ARCHIVE-LOI-2026-10-16.md  Pièce Claude et conditions de compatibilité des preuves
    │   ├── inventaire-sources-fin-relecture-2026-10-16.json  Inventaire courant des 239 liaisons cas/source
    │   ├── cases-a.json                  Douze cas neufs, non gelés
    │   ├── cases-b.json                  Douze cas de réserve, non gelés
    │   └── profiles-v1.json              Quatre profils exacts proposés avant gel
    ├── prompt-claude-code.md             Protocole sous-agents Claude Code (lit cas-de-test.json)
    ├── cas-co-activation.md              Cas transverse drh-fpt × recherche-juridique
    └── rapports/                         Rapports datés et preuves de validation
        ├── ETAT-PR18-2026-10-12.md        État courant, références par date et SHA
        ├── CONTEXTE-PR18-2026-10-12.md    Mesure locale du candidat technique
        ├── CONTEXTE-PR18-2026-10-12.json  Données par cas et empreintes
        ├── CONTEXTE-v0.7.0.md            Mesure historique du 19 septembre 2026
        ├── CONTEXTE-PR18-2026-10-11.md    Mesure du commit testé de la PR18
        ├── CONTEXTE-PR18-2026-10-11.json  Données et provenance de cette mesure
        ├── VALIDATION-PR18-2026-10-11.md  Deux campagnes finales et historique
        ├── REVUE-PR18-2026-10-12.md       Corrections, sources relues et limites
        ├── SOURCES-REVUE-PR18-2026-10-12.zip  Sources primaires de cette relecture
        ├── SOURCES-JEUX-PR18-2026-10-12.zip  Sources publiques des deux jeux neufs
        ├── PREUVES-PR18-2026-10-11.zip    Réponses, jugements et sources brutes
        ├── relecture-24-cas-2026-10-15.md  Rapport fourni pour les corrections T73
        └── RAPPORT-2026-06-27.md         Campagne 10 cas (v0.4.2, archivée)
```

## Apprentissage et amélioration

Le skill s'améliore par une boucle pilotée et traçable :

- `JOURNAL.md` recense lacunes, erreurs, cas nouveaux et livrables
  récurrents ;
- la relecture du journal alimente de nouvelles versions, consignées dans
  `CHANGELOG.md` ;
- une auto-vérification à chaque sortie élève la qualité sans réécriture.

Aucune donnée nominative d'agent ne doit être consignée : décrire les cas
de façon anonymisée.

## Dépendance

Le skill **`recherche-juridique`** (v2.2.0 ou supérieure) est obligatoire pour
le fonctionnement nominal. Sans lui, `drh-fpt` bascule explicitement en mode
dégradé : cadrage et méthode de contrôle restent disponibles, mais aucune
valeur exacte, procédure détaillée ou conclusion juridiquement engageante
n'est livrée sans vérification (voir Validation).

## Installation et usage

**Sur Claude / Claude Code** : charger le dossier du skill (`SKILL.md` +
`references/` + `assets/`) — ou l'archive de la release — comme skill. Il
s'active automatiquement sur les questions RH territoriales.

**Sur un autre LLM** : coller le contenu de `drh-fpt-bundle-pour-LLM.md` en tête
de conversation (instructions système). Les règles, branches, modules et
gabarits de livrables y sont consolidés. Un environnement qui sait charger des
fichiers à la demande peut utiliser `scripts/context_loader.py` pour réduire le
contexte sans retirer le noyau de sécurité.

## Validation

Le skill est éprouvé par un dispositif de tests anti-triche (sous-agents
répondant/juge à contextes séparés — voir `tests/`) :

- **Campagne 10 cas** (v0.4.2, 2026-06-27) : **10/10 réussites, moyenne
  4,9/5, 0 référence inventée** ; les réserves détectées ont été corrigées
  (v0.4.2 → v0.4.5) puis re-testées.
- **Co-activation réelle** avec `recherche-juridique` (abandon de poste) :
  **réussite 5/5 sur 9 critères**.
- Historique : 3 tests internes initiaux + 5 portages externes (Gemini,
  ChatGPT, Grok réussis ; Vibe conservé comme contre-exemple).
- **PR18, candidate non publiée** : [état daté et références par SHA](tests/rapports/ETAT-PR18-2026-10-12.md).
  Développement historique, contrôles locaux, mesures de contexte et
  qualification en préparation y sont distingués. Les jeux neufs A/B et
  barèmes restent à approuver par Jo. Aucun gel ni lancement nouveau.

Détail : `tests/rapports/`, `JOURNAL.md`, `CHANGELOG.md`.

## Licence

Copyright (c) 2026 Jonathan BRISSON (@brissonjo-sudo)
Licensed under the EUPL

À compter de cette version, ce dépôt est diffusé sous licence publique de l'Union européenne (EUPL) 1.2 : texte anglais dans `LICENSE`, texte français dans `LICENCE.fr.txt`. Toutes les versions linguistiques de l'EUPL approuvées par la Commission européenne ont la même valeur (article 13 de la licence).

Les versions antérieures restent sous licence Creative Commons Attribution-Partage dans les mêmes conditions 4.0 (CC-BY-SA-4.0), irrévocable pour les copies déjà diffusées.

## Version

Version courante : voir l'en-tête YAML de `SKILL.md` (source unique) et le
détail des évolutions dans `CHANGELOG.md`.
