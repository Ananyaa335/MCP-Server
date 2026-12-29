import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport

CLIENT_DIR = Path(__file__).resolve().parent
SERVER_DIR = CLIENT_DIR.parent / "MCP-Server"
SERVER_PYTHON = SERVER_DIR / ".venv" / "Scripts" / "python.exe"
SERVER_SCRIPT = SERVER_DIR / "main.py"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Connect to the local city events and places MCP server."
    )
    parser.add_argument(
        "--city",
        default="Chennai",
        help="City for the events and shows lookup (default: Chennai).",
    )
    parser.add_argument(
        "--places-city",
        default="Bangalore",
        help="City for the restaurants and cafes lookup (default: Bangalore).",
    )
    return parser.parse_args()


async def run_client(city: str, places_city: str) -> None:
    if not SERVER_PYTHON.is_file():
        raise FileNotFoundError(
            f"Server Python environment was not found at {SERVER_PYTHON}. "
            "Create/install the MCP-Server environment first."
        )
    if not SERVER_SCRIPT.is_file():
        raise FileNotFoundError(f"MCP server entry point not found: {SERVER_SCRIPT}")

    transport = StdioTransport(
        command=str(SERVER_PYTHON),
        args=[str(SERVER_SCRIPT)],
        cwd=str(SERVER_DIR),
        env=os.environ.copy(),
    )
    async with Client(transport) as client:
        tools = await client.list_tools()
        print("Connected to MCP server. Available tools:")
        for tool in tools:
            print(f"- {tool.name}: {tool.description}")

        calls = (
            ("get_city_events", {"city": city}),
            ("get_city_restaurants_and_cafes", {"city": places_city}),
        )
        for name, arguments in calls:
            result = await client.call_tool(name, arguments)
            print(f"\n{name}({json.dumps(arguments)}):")
            print(json.dumps(result.data, indent=2, ensure_ascii=False))


def main() -> None:
    args = parse_args()
    try:
        asyncio.run(run_client(args.city, args.places_city))
    except Exception as exc:
        print(f"MCP client failed: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
