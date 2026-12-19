from app.archive import WINDOW_SECONDS, RecentWindow


def test_recent_window_does_not_fail_after_rotation(monkeypatch):
    current = 100.0
    monkeypatch.setattr("app.archive.time.monotonic", lambda: current)
    win = RecentWindow()

    # Перші два виклики до ротації
    assert win.observe(1) is None
    assert win.observe(2) is None
    assert win.observe(3) == 1.5

    # Час перевищив WINDOW_SECONDS — вікно має оновитись без ZeroDivisionError
    current += WINDOW_SECONDS + 1
    results = [win.observe(i) for i in range(9)]
    assert all(r is None or isinstance(r, float) for r in results)
