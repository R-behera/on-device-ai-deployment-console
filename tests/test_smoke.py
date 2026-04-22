from src.app.main import app


def test_title():
    assert app.title == 'On-Device AI Deployment Console'
