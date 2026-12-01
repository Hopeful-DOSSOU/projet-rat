"""Chiffrement TLS des échanges entre le serveur et les agents.

Le serveur présente un certificat auto-signé ; l'agent vérifie ce même
certificat (pinned certificate) avant d'échanger des données.
"""

import ssl
from pathlib import Path

CERT_DIR = Path(__file__).resolve().parent / "certs"


def server_context() -> ssl.SSLContext:
    """Contexte TLS côté serveur (certificat + clé privée)."""
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(CERT_DIR / "server.crt", CERT_DIR / "server.key")
    return context


def client_context() -> ssl.SSLContext:
    """Contexte TLS côté agent (vérification du certificat serveur)."""
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.verify_mode = ssl.CERT_REQUIRED
    context.load_verify_locations(CERT_DIR / "server.crt")
    return context
