import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "ferramentas"))

import confere  # noqa: E402
import iniciar  # noqa: E402
import nova_ficha  # noqa: E402
import painel  # noqa: E402
import pontas  # noqa: E402
import variantes  # noqa: E402


class Pontas(unittest.TestCase):
    def setUp(self):
        texto = pontas.ler_texto(RAIZ / "exemplo" / "arvore.ged")
        self.pessoas, self.familias = pontas.ler_gedcom(texto)

    def test_numeracao_e_faltas(self):
        numeros = pontas.linha_direta(self.pessoas, self.familias, "I1")
        self.assertEqual(numeros[10], "I10")
        self.assertEqual(
            pontas.pontas(numeros),
            [(3, "pai e mãe"), (4, "pai e mãe"), (5, "mãe"), (10, "pai e mãe")],
        )

    def test_viva(self):
        self.assertTrue(pontas.viva(self.pessoas["I1"], 1))
        self.assertFalse(pontas.viva(self.pessoas["I10"], 10))

    def test_ciclo_nao_trava(self):
        pessoas = {"A": {"nome": "A", "famc": ["F"], "BIRT": {}, "DEAT": None}}
        self.assertEqual(pontas.linha_direta(pessoas, {"F": {"HUSB": "A", "WIFE": None}}, "A"), {1: "A"})


class Fichas(unittest.TestCase):
    def test_ficha_traz_fontes_do_pais_certo(self):
        texto = nova_ficha.montar("Pietro Fontebella", 40, "italia", "01/01/2027")
        for codigo in ("G1", "B1", "I2"):
            self.assertIn(f"| {codigo} |", texto)
        self.assertNotIn("| E1 |", texto)
        self.assertNotIn("{{", texto)

    def test_painel(self):
        with tempfile.TemporaryDirectory() as pasta:
            pasta = Path(pasta)
            (pasta / "00040_x.md").write_text(
                nova_ficha.montar("Pietro Fontebella", 40, "brasil", "01/01/2027"), encoding="utf-8"
            )
            saida = painel.montar(pasta)
        self.assertIn("**Próxima da fila:** 40. Pietro Fontebella", saida)
        self.assertIn("| ABERTA | pai e mãe |", saida)

    def test_iniciar_nao_sobrescreve(self):
        with tempfile.TemporaryDirectory() as pasta:
            pasta = Path(pasta)
            iniciar.iniciar(pasta)
            (pasta / "DOSSIE.md").write_text("meu", encoding="utf-8")
            self.assertEqual(iniciar.iniciar(pasta), [])
            self.assertEqual((pasta / "DOSSIE.md").read_text(encoding="utf-8"), "meu")


class Variantes(unittest.TestCase):
    def test_grafias(self):
        self.assertIn("Fontebela", variantes.variantes("Fontebella"))
        self.assertIn("Dalpozzo", variantes.variantes("Dal Pozzo"))
        self.assertIn("Escarpa", variantes.variantes("Scarpa"))
        self.assertIn("Lopes", variantes.variantes("López"))


class Confere(unittest.TestCase):
    def test_repositorio_limpo(self):
        self.assertEqual(confere.dados_pessoais() + confere.links_quebrados() + confere.roteiros(), [])

    def test_pega_dado_pessoal(self):
        with tempfile.TemporaryDirectory() as pasta:
            pasta = Path(pasta)
            codigo = "AB1C" + "-" + "XY2"
            (pasta / "a.md").write_text("fulano" + "@" + "exemplo.com\n" + codigo + "\n", encoding="utf-8")
            self.assertEqual(len(confere.dados_pessoais(pasta)), 2)


if __name__ == "__main__":
    unittest.main()
