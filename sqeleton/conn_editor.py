import sys
import re
from concurrent.futures import ThreadPoolExecutor
import toml

from runtype import dataclass

try:
    import textual
except ModuleNotFoundError:
    raise ModuleNotFoundError(
        "Error: Cannot find the TUI library 'textual'. Please install it using `pip install sqeleton[tui]`"
    )

from textual.app import App, ComposeResult
from textual.containers import Vertical, Container, Horizontal
from textual.widgets import Header, Footer, Input, Label, Button, ListView, ListItem

from textual_select import Select

from .databases._connect import DATABASE_BY_SCHEME
from . import connect


class ContentSwapper(Container):
    def __init__(self, *initial_widgets, **kw):
        self.container = Container(*initial_widgets)
        super().__init__(**kw)

    def compose(self):
        pass

    def new_content(self, *new_widgets):
        pass


def test_connect(connect_dict):
    pass


@dataclass
class Config:
    config: dict

    @property
    def databases(self):
        pass

    def add_database(self, name: str, db: dict):
        pass

    def remove_database(self, name):
        pass


class EditConnection(Vertical):
    def __init__(self, db_name: str, config: Config) -> None:
        self._db_name = db_name
        self._config = config
        super().__init__()

    def compose(self):
        pass

    def create_params(self):
        pass

    def on_select_changed(self, event: Select.Changed) -> None:
        pass

    def _get_connect_dict(self):
        pass

    async def on_button_pressed(self, event: Button.Pressed) -> None:
        pass

    def save(self, connect_dict):
        pass


class ListOfConnections(Vertical):
    def __init__(self, config: Config, **kw):
        self.config = config
        super().__init__(**kw)

    def compose(self) -> ComposeResult:
        pass

    def on_list_view_highlighted(self, h: ListView.Highlighted):
        pass


class ConnectionEditor(App):
    CSS = """
    #conn_list {
        display: block;
        dock: left;
        height: 100%;
        max-width: 30%;
        margin: 1
    }

    #edit {
        margin: 1
    }

    #test_and_save {
        margin: 1
    }
    #save_without_test {
        margin: 1
    }

    .margin-bottom-1 {
        margin-bottom: 1
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("d", "toggle_dark", "Toggle dark mode"),
        ("insert", "add_conn", "Add new connection"),
        ("delete", "del_conn", "Delete selected connection"),
        ("t", "test_conn", "Test selected connection"),
        ("a", "test_all_conns", "Test all connections"),
    ]

    def run(self, toml_path, **kw):
        self.toml_path = toml_path
        try:
            with open(self.toml_path) as f:
                self.config = Config(toml.load(f))
        except FileNotFoundError:
            self.config = Config({})

        return super().run(**kw)

    def config_changed(self):
        pass

    def compose(self) -> ComposeResult:
        """Create child widgets for the app."""
        pass

    def action_toggle_dark(self) -> None:
        """An action to toggle dark mode."""
        pass

    def action_add_conn(self):
        pass

    def _selected_connection(self):
        pass

    def action_del_conn(self):
        pass

    def _test_existing_db(self, name):
        pass

    def action_test_conn(self):
        pass

    def action_test_all_conns(self):
        pass


def main(toml_path: str):
    app = ConnectionEditor()
    app.run(toml_path)


if __name__ == "__main__":
    main(sys.argv[1])
