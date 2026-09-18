import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pytest


@pytest.fixture(autouse=True)
def _close_figures():
    yield
    plt.close("all")


@pytest.fixture(autouse=True)
def _silent_show(monkeypatch):
    monkeypatch.setattr("matplotlib.pyplot.show", lambda *args, **kwargs: None)
