import logging

from rat_lab.cli import SESSIONS, show_sessions


def test_session_ids_are_unique() -> None:
    session_ids = [session.session_id for session in SESSIONS]

    assert len(session_ids) == len(set(session_ids))


def test_all_sessions_are_simulated() -> None:
    assert SESSIONS
    assert all(session.status == "simulée" for session in SESSIONS)


def test_show_sessions_logs_every_session(caplog) -> None:
    with caplog.at_level(logging.INFO):
        show_sessions()

    for session in SESSIONS:
        assert session.session_id in caplog.text
