import io

from rat_lab.protocol import (
    ProtocolError,
    read_frame,
    to_bytes,
    to_text,
    write_frame,
)


def test_round_trip_preserves_payload() -> None:
    stream = io.BytesIO()
    payload = b"bonjour"

    write_frame(stream, payload)
    stream.seek(0)

    assert read_frame(stream) == payload


def test_read_frame_raises_on_closed_stream() -> None:
    stream = io.BytesIO(b"\x00\x00\x00\x05bonj")

    try:
        read_frame(stream)
    except ProtocolError:
        pass
    else:
        raise AssertionError("ProtocolError attendue")


def test_text_helpers_are_symmetric() -> None:
    text = "hélène"
    assert to_text(to_bytes(text)) == text
