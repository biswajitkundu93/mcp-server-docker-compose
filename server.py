"""Read-Only MCP Server for Docker Compose Stack Inspection."""

import subprocess
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("docker-compose")


def _compose(project_dir: str, args: list[str]) -> str:
    result = subprocess.run(
        ["docker", "compose", *args],
        cwd=project_dir,
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
    return result.stdout.strip() or result.stderr.strip()


@mcp.tool()
def compose_ps(project_dir: str = ".") -> str:
    """List Docker Compose services and their current status."""
    return _compose(project_dir, ["ps", "--format", "json"])


@mcp.tool()
def compose_logs(service: str, project_dir: str = ".", tail: int = 50) -> str:
    """Tail recent logs for a Docker Compose service."""
    safe_tail = max(1, min(tail, 200))
    return _compose(project_dir, ["logs", "--no-color", f"--tail={safe_tail}", service])


if __name__ == "__main__":
    mcp.run()
