"""Protocole d'échange entre le serveur et les agents.

Chaque message est une trame : longueur sur 4 octets (big-endian)
suivie de la charge utile (texte UTF-8 ou données brutes).
"""

import struct
from typing import BinaryIO

HEADER = struct.Struct(">I")


class ProtocolError(Exception):
    """Erreur de protocole lors de l'échange des trames."""


def write_frame(stream: BinaryIO, payload: bytes) -> None:
    """Écrire une trame complète sur le flux."""
    stream.write(HEADER.pack(len(payload)))
    stream.write(payload)
    stream.flush()


def read_exact(stream: BinaryIO, size: int) -> bytes:
    data = bytearray()
    while len(data) < size:
        chunk = stream.read(size - len(data))
        if not chunk:
            raise ProtocolError("Connexion fermée en cours de lecture.")
        data.extend(chunk)
    return bytes(data)


def read_frame(stream: BinaryIO) -> bytes:
    (length,) = HEADER.unpack(read_exact(stream, HEADER.size))
    return read_exact(stream, length)


def to_bytes(text: str) -> bytes:
    """Encoder un texte en charge utile UTF-8."""
    return text.encode("utf-8")


def to_text(payload: bytes) -> str:
    """Décoder une charge utile UTF-8 en texte."""
    return payload.decode("utf-8")
