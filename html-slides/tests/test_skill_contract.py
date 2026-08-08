import unittest
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]


class HtmlSlidesSkillContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill_md = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        cls.openai_yaml = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")

    def test_skill_frontmatter_and_instructions_are_present(self):
        self.assertTrue(self.skill_md.startswith("---\n"))
        self.assertIn("name: html-slides", self.skill_md)
        self.assertIn(
            "description: HTMLで連続スクロール型のプレゼンテーションやスライドを設計・制作する。",
            self.skill_md,
        )
        for instruction in [
            "一枚の連続したHTMLとして構成し、章の境界をグラデーションと余白で自然につなぐ。",
            "背景を画面幅いっぱいに流し、その上に背景の色と光を透過するLiquid Glassサイドバーを固定する。",
            "現在地ナビ、左下タイマー、右下の章別注釈を実装し、レスポンシブ対応と動作検証を行う。",
        ]:
            self.assertIn(instruction, self.skill_md)

    def test_openai_interface_is_agent_ready(self):
        self.assertIn('display_name: "HTMLスライド"', self.openai_yaml)
        self.assertIn(
            'short_description: "連続スクロール型のLiquid Glass HTMLスライドを設計・制作"',
            self.openai_yaml,
        )
        self.assertIn(
            'default_prompt: "Use $html-slides to create a continuous-scrolling HTML presentation with Liquid Glass navigation."',
            self.openai_yaml,
        )


if __name__ == "__main__":
    unittest.main()
