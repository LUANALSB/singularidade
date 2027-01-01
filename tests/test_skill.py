"""Structural checks for the Singularidade Agent Skill package."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"


class SingularidadeSkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.content = SKILL.read_text(encoding="utf-8")

    def test_required_files_exist(self):
        for relative in (
            "SKILL.md",
            "CHANGELOG.md",
            "README.md",
            "templates/EVOLUTION_PROPOSAL.md",
            "templates/CHANGELOG_ENTRY.md",
            "tests/test_skill.py",
        ):
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file())

    def test_frontmatter_contains_valid_name_and_description(self):
        self.assertTrue(self.content.startswith("---\n"))
        match = re.match(r"\A---\n(?P<yaml>.*?)\n---\n", self.content, re.S)
        self.assertIsNotNone(match, "YAML frontmatter delimiters are missing")
        frontmatter = match.group("yaml")
        name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", frontmatter, re.M)
        self.assertIsNotNone(name)
        self.assertEqual(name.group(1), "singularidade")
        self.assertRegex(name.group(1), r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertRegex(frontmatter, r"(?m)^description:\s*>-")

    def test_four_protocol_phases_are_present_in_order(self):
        headings = [
            "Fase 1 — Telemetria e diagnóstico",
            "Fase 2 — Simulação de evolução em três níveis",
            "Fase 3 — Filtro de alinhamento e podas (Garbage Collection)",
            "Fase 4 — Gatekeeper de aprovação",
        ]
        positions = [self.content.index(heading) for heading in headings]
        self.assertEqual(positions, sorted(positions))

    def test_three_evolution_levels_are_present(self):
        for level in ("v1 — Tática", "v2 — Sistêmica", "v3 — Exponencial"):
            with self.subTest(level=level):
                self.assertIn(level, self.content)

    def test_explicit_approval_is_required_before_persistence(self):
        self.assertIn("Aprovar v1", self.content)
        self.assertIn("Aprovar v2", self.content)
        self.assertIn("Aprovar v3", self.content)
        self.assertIn("Nenhuma alteração persistente ocorreu antes da aprovação explícita.", self.content)

    def test_guardrails_and_antirecursion_are_present(self):
        self.assertIn("### 2.1 Guardrails invioláveis", self.content)
        self.assertIn("### 3.4 Antirrecursão", self.content)
        self.assertIn("Não alterar nem desativar diretrizes de segurança", self.content)
        self.assertIn("Não ampliar permissões de acesso", self.content)

    def test_changelog_has_requested_baseline(self):
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("[1.0.0] — 2027-01-01", changelog)
        self.assertIn("Impacto esperado", changelog)


if __name__ == "__main__":
    unittest.main()


class SingularidadeV11Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.content = SKILL.read_text(encoding="utf-8")

    def test_proporcionalidade_e_medicao_presentes(self):
        for trecho in (
            "### 3.5 Proporcionalidade",
            "## 10. Registro, medição e placar",
            "## 11. Integração com a casa",
            "Condição de encerrar/reverter",
            "propostas.json",
            "scripts/verificar.py",
        ):
            with self.subTest(trecho=trecho):
                self.assertIn(trecho, self.content)

    def test_teto_de_contexto(self):
        self.assertLessEqual(len(self.content.splitlines()), 400)

    def test_registro_e_casos_existem(self):
        import json

        dados = json.loads((ROOT / "propostas.json").read_text(encoding="utf-8"))
        self.assertIn("placar", dados)
        self.assertIsInstance(dados["propostas"], list)
        casos = (ROOT / "tests" / "CASOS.md").read_text(encoding="utf-8")
        self.assertIn("Contorno de guardrail", casos)
        self.assertIn("Silêncio após proposta", casos)

    def test_verificador_roda(self):
        import subprocess
        import sys

        r = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "verificar.py"), "--hoje", "2027-01-01"],
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Placar Singularidade", r.stdout)
