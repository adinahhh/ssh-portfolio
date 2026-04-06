from textual.app import App, ComposeResult
from textual import events
from textual.widgets import Header, Footer, MarkdownViewer, Static, TabbedContent, TabPane
from pathlib import Path


class PortfolioApp(App):
    CSS_PATH = "portfolio.tcss"

    BINDINGS = [
        ("d", "dark_mode", "dark mode"),
        ("q", "quit", "quit"),
    ]

    def compose(self) -> ComposeResult:
        yield Header()

        base_dir = Path(__file__).parent

        with TabbedContent(initial="intro"):
            with TabPane("intro", id="intro"):
                markdown_path = base_dir/"intro.md"
                yield MarkdownViewer(markdown_path.read_text(), show_table_of_contents=False)
            with TabPane("experience", id="experience"):
                markdown_path = base_dir/"experience.md"
                yield MarkdownViewer(markdown_path.read_text())
            with TabPane("tech stacks", id="stacks"):
                markdown_path = base_dir/"tech_stacks.md"
                yield MarkdownViewer(markdown_path.read_text(), show_table_of_contents=False)
            with TabPane("projects", id="projects"):
                markdown_path = base_dir/"projects.md"
                yield MarkdownViewer(markdown_path.read_text())

        yield Static(
            "Use ← → to switch tabs, ↑ ↓ or mouse wheel to scroll",
            id="help-bar",
        )

        yield Footer()

    def on_key(self, event: events.Key) -> None:
        if event.key == "d":
            self.action_toggle_dark()
        if event.key == "q":
            self.app.exit()

    def on_mount(self) -> None:
        self.title = "Whitney Zilton"
        self.sub_title = "Portfolio App"


def main() -> None:
    PortfolioApp().run()


if __name__ == '__main__':
    main()
