from testcontainers.core.container import DockerContainer
from testcontainers.core.wait_strategies import LogMessageWaitStrategy


def test_alpine_container_echoes_greeting() -> None:
    """A container prints the expected output to its logs."""
    container = DockerContainer("alpine:3.20").with_command(
        "echo Hello from templatepy!"
    )
    container.waiting_for(LogMessageWaitStrategy("Hello from templatepy!"))

    with container:
        logs = container.get_logs()[0].decode()

    assert "Hello from templatepy!" in logs
