from src.app.main import app


def test_app_has_layout():
    """Verify that the Dash application has a layout."""
    assert app.layout is not None

