
import socket


# LabRecorder Remote Control Socket settings
RCS_HOST = "127.0.0.1"
RCS_PORT = 22345
RCS_TIMEOUT = 3.0


class LabRecorderError(RuntimeError):
    """Raised when communication with LabRecorder fails."""
    pass


def send_command(command: str) -> None:
    """
    Send a command to LabRecorder through its Remote Control Socket.

    Commands are newline-terminated, as required by LabRecorder's RCS.
    Raises LabRecorderError if the TCP connection or transmission fails.
    """

    allowed_commands = {"start", "stop", "update", "select all"}

    if command not in allowed_commands:
        raise ValueError(f"Unsupported LabRecorder command: {command}")

    try:
        with socket.create_connection(
            (RCS_HOST, RCS_PORT),
            timeout=RCS_TIMEOUT
        ) as sock:

            sock.sendall(f"{command}\n".encode("utf-8"))

    except OSError as exc:
        raise LabRecorderError(
            f"Could not send '{command}' to LabRecorder: {exc}"
        ) from exc


def start_recording() -> None:
    """Request that LabRecorder start recording."""
    send_command("start")


def stop_recording() -> None:
    """Request that LabRecorder stop recording."""
    send_command("stop")

def select_all_streams() -> None:
    """Select all currently available streams in LabRecorder."""
    send_command("select all")