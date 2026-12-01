import logging
from dataclasses import dataclass

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Session:
    session_id: str
    label: str
    status: str


SESSIONS = [
    Session("demo-1", "Machine fictive A", "simulée"),
    Session("demo-2", "Machine fictive B", "simulée"),
]


def show_help() -> None:
    logger.info("Commandes disponibles :")
    logger.info("  help               Afficher cette aide")
    logger.info("  sessions           Afficher les sessions fictives")
    logger.info("  interact <id>      Consulter une session fictive")
    logger.info("  quit               Quitter")


def show_sessions() -> None:
    for session in SESSIONS:
        logger.info("%s — %s (%s)", session.session_id, session.label, session.status)


def interact(session_id: str) -> None:
    session = next(
        (item for item in SESSIONS if item.session_id == session_id),
        None,
    )
    if session is None:
        logger.warning("Session inconnue : %s", session_id)
        return

    logger.info("Session fictive : %s — tape 'back' pour revenir.", session.label)
    while True:
        command = input(f"{session_id} (simulation)> ").strip().lower()
        if command in {"back", "quit", "exit"}:
            return
        if command == "help":
            logger.info("Commandes de démonstration : info, back")
        elif command == "info":
            logger.info("Données fictives : statut=%s", session.status)
        elif command:
            logger.warning("Commande inconnue. Tape 'help'.")


def main() -> None:
    logger.info("Console de démonstration locale. Tape 'help'.")

    while True:
        parts = input("demo> ").strip().split(maxsplit=1)
        if not parts:
            continue

        command = parts[0].lower()
        argument = parts[1] if len(parts) == 2 else ""

        if command == "help":
            show_help()
        elif command == "sessions":
            show_sessions()
        elif command == "interact" and argument:
            interact(argument)
        elif command in {"quit", "exit"}:
            logger.info("Fin de la démonstration.")
            return
        else:
            logger.warning("Commande inconnue ou argument manquant. Tape 'help'.")


if __name__ == "__main__":
    main()
