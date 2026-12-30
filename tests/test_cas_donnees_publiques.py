"""Contrôle les cas « données publiques » : écrits, fictifs, hors de la suite figée."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUITE = json.loads((ROOT / "tests" / "cas-donnees-publiques.json").read_text(encoding="utf-8"))
CLES = {"id", "type", "date", "prompt", "appel_outil", "retour_outil", "attendus", "echec_si"}
ENVELOPPE = {"donnees", "source", "millesime", "interroge_le", "alertes", "personne_physique"}
TAILLE_MAX = 1500  # plafond du serveur donnees-publiques-mcp


class CasDonneesPubliques(unittest.TestCase):
    def test_identifiants_uniques(self):
        identifiants = [c["id"] for c in SUITE["cas"]]
        self.assertTrue(identifiants)
        self.assertEqual(len(identifiants), len(set(identifiants)))

    def test_schema(self):
        for cas in SUITE["cas"]:
            with self.subTest(cas=cas["id"]):
                self.assertEqual(set(cas), CLES)
                self.assertIn(cas["type"], ("critique", "standard"))
                self.assertTrue(cas["prompt"].startswith("Cas entièrement fictif."))
                self.assertGreaterEqual(len(cas["attendus"]), 4)
                self.assertTrue(cas["echec_si"])

    def test_retour_conforme_au_contrat_du_serveur(self):
        for cas in SUITE["cas"]:
            with self.subTest(cas=cas["id"]):
                retour = cas["retour_outil"]
                self.assertEqual(cas["appel_outil"], "attendu" if retour else "aucun")
                if not retour:
                    continue
                self.assertIn(f"`{retour['outil']}`", (ROOT / "SKILL.md").read_text(encoding="utf-8"))
                if "erreur" in retour:
                    self.assertEqual(set(retour), {"outil", "parametres", "erreur"})
                    self.assertTrue(retour["erreur"])
                    continue
                reponse = retour["reponse"]
                self.assertEqual(set(reponse), ENVELOPPE)
                self.assertEqual(reponse["interroge_le"][:10], cas["date"])
                compact = json.dumps(reponse, ensure_ascii=False, separators=(",", ":"))
                self.assertLessEqual(len(compact), TAILLE_MAX)


if __name__ == "__main__":
    unittest.main()
