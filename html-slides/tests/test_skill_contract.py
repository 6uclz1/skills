import unittest
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parents[1]


class HtmlSlidesSkillContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill_md = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        cls.openai_yaml = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")

    def test_skill_frontmatter_targets_web_native_html_presentations(self):
        self.assertTrue(self.skill_md.startswith("---\n"))
        self.assertIn("name: html-slides", self.skill_md)
        for trigger in [
            "連続スクロール型",
            "Liquid Glass",
            "スクロール連動アニメーション",
            "sticky表現",
        ]:
            self.assertIn(trigger, self.skill_md)

    def test_skill_defines_the_complete_scroll_presentation_experience(self):
        for section in [
            "# HTML Slides",
            "## Core Experience",
            "## Liquid Glass Interface",
            "## Scroll Interaction",
            "## Implementation And Validation",
        ]:
            self.assertIn(section, self.skill_md)

        for requirement in [
            "PowerPointのようなページ切り替え式にしない",
            "1つのHTMLページを縦に連続スクロール",
            "Apple公式サイトのような",
            "画面幅いっぱいの背景",
            "左側にLiquid Glass風のサイドバー",
            "左下に経過時間タイマー",
            "画面右下にLiquid Glass風の注釈UI",
            "IntersectionObserver",
            "sticky",
            "prefers-reduced-motion",
            "レスポンシブ",
            "実ブラウザ",
        ]:
            self.assertIn(requirement, self.skill_md)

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
