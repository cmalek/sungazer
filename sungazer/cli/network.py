"""Network management commands for Sungazer PVS6 API."""

import json

import click
from rich.console import Console
from rich.table import Table

from sungazer.cli.main import OddTypeEncoder, handle_exceptions
from sungazer.models.network import Interface


@click.group(help="Network information commands.")
def network():
    """
    Network management commands.

    These commands allow you to view and manage network interfaces on the
    Sungazer PVS6 device, including WiFi, cellular, and Ethernet connections.
    """


@network.command(name="list", help="Get the list of network interfaces.")
@click.pass_context
@handle_exceptions
def list_networks(ctx):
    """
    Get the list of network interfaces on the Sungazer PVS6 device.

    This command retrieves information about all network interfaces configured
    on the device, including their status, IP addresses, connection types,
    and operational state.

    Returns:
        Network interface information including:
        - Interface types (WiFi, cellular, Ethernet)
        - Connection status and IP addresses
        - Signal strength and provider information
        - Overall system connectivity status

    """
    client = ctx.obj["client"]
    output_format = ctx.obj["output_format"]

    result = client.network.list()
    if output_format == "json":
        click.echo(json.dumps(result.model_dump(), indent=2, cls=OddTypeEncoder))
    elif output_format == "table":
        console = Console()

        interfaces_data = result.model_dump()
        statuses = interfaces_data.get("networkstatus", {})
        interfaces = statuses.get("interfaces", []) if statuses else []

        if not interfaces:
            console.print("No interfaces found")
            return

        click.secho(
            f"Network Check Status: {interfaces_data['result']}",
            bold=True,
            fg="green" if result.result == "success" else "red",
        )
        console.print()
        for interface in interfaces:
            table = Table(
                title=f"{interface.get('type', 'Unknown')}",
                caption=f"{Interface.DESCRIPTIONS[interface.get('type', 'Unknown')]}",
                show_header=True,
                header_style="bold magenta",
            )
            table.add_column("Key", style="cyan", no_wrap=True)
            table.add_column("Value", style="green")
            for key, value in interface.items():
                if isinstance(value, (dict, list)):
                    formatted_value = json.dumps(value, indent=2, cls=OddTypeEncoder)
                else:
                    formatted_value = str(value)
                table.add_row(key, formatted_value)
            console.print(table)
            console.print()
