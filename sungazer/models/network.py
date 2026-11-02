from ipaddress import IPv4Address
from typing import ClassVar

from pydantic import BaseModel, Field, field_validator


class Interface(BaseModel):
    """
    Network interface model representing a communication interface in the system.

    This model captures details about network interfaces such as WiFi, cellular,
    or Ethernet connections. It includes connectivity status, addressing information,
    and interface-specific details like signal strength and operational state.

    This is part of the ``Command=Get_Comm`` response in :py:class:`GetCommResponse`.

    Interface types:

    - ``wan``: The hard line WAN interface, if you use ethernet to connect to
      the internet.
    - ``lan``: The LAN interface, which is what we use to connect to the PVS6.
    - ``cell``: The cellular interface, which is used to connect to the cellular
      network.  No longer available on the PVS6.
    - ``sta0``: The WiFi interface, if your PVS6 is configured to use WiFi to reach
      the internet.
    - ``plc``: The PLC interface, an RS485 network which connects your microinverters, batteries, etc.
        PVS6, batteries, etc.  This is used by the PVS6 to interact with the
        solar devices.
    """

    DESCRIPTIONS: ClassVar[dict[str, str]] = {
        "wan": (
            "The hard line WAN interface, if you use ethernet to connect "
            "to the internet."
        ),
        "lan": (
            "The LAN interface, which is what we use to connect to the PVS6. "
            "This is the interface that the PVS6 uses to connect to the internet."
        ),
        "cell": (
            "The cellular interface, which is used to connect to the cellular "
            "network. No longer used on the PVS6 post 2025-04-15."
        ),
        "sta0": (
            "The WiFi interface, if your PVS6 is configured to use WiFi to "
            "reach the internet."
        ),
        "plc": (
            "The PLC interface, an RS485 network which connects your microinverters, "
            "batteries, etc. This is used by the PVS6 to interact with the solar "
            "devices."
        ),
    }

    #: The WiFi SSID.  Only shows for the WiFi interface.
    ssid: str | None = Field(None, examples=["Laneakea"])
    #: The status of the interface.  Don't know what the valid values are.
    status: str | None = Field(None, examples=["not registered"])
    #: If the interface is paired.  Only shows for the ``plc`` interface.
    pairing: str | None = Field(None, examples=["unpaired"])
    #: The speed of the interface.  Only shows for the ``plc`` interface.
    speed: int | None = Field(None, examples=[5])
    is_primary: bool | None = Field(
        None,
        description=(
            "If ``True``, this is the primary interface.  Only shows for "
            "the ``cell`` interface."
        ),
        examples=[True],
    )
    is_always_on: bool | None = Field(
        False,  # noqa: FBT003
        description=(
            "If ``True``, this interface is always on, only shows for cell interface"
        ),
        examples=[True],
    )
    #: Provider name for cellular interfaces.  Only shows for cellular interfaces.
    provider: str | None = Field(None, examples=["Verizon"])
    #: The SIM status for cellular interfaces.  Only shows for cellular interfaces.
    sim: str | None = Field(None, examples=["SIM_READY"])
    #: Whether the interface is connected.  Shows for all interfaces.
    link: str | None = Field(None, examples=["connected", "disconnected"])
    #: The name of the interface.  Shows for all interfaces.
    interface: str | None = Field(None, examples=["wan", "lan", "cell", "sta0", "plc"])
    #: If the internet is reachable?  Shows for all interfaces.
    internet: str | None = Field(None, examples=["up", "down"])
    #: The IP address of the interface.  Shows for ``wan``, ``lan``, ``sta0``,
    #: and ``plc`` interfaces.
    ipaddr: IPv4Address | None = Field(None, examples=["192.168.0.125"])
    #: The mode of the interface, e.g. wan, lan, etc.  Shows for all interfaces.
    mode: str | None = Field(None, examples=["wan", "lan", "cell", "sta0", "plc"])
    #: For cellular interfaces, whether the modem is ready.
    modem: str | None = Field(None, examples=["MODEM_OK"])
    #: Whether SMS is reachable.  Shows for all interfaces.
    sms: str | None = Field(None, examples=["reachable", "unreachable"])
    #: The state of the interface, e.g. up, down, etc.  Shows for all interfaces.
    state: str | None = Field(None, examples=["up", "down"])
    #: The signal strength of the interface.  Shows for ``sta0`` interface.
    signal: int | None = Field(None, examples=[-48])

    @field_validator("ipaddr", mode="before")
    @classmethod
    def parse_ipaddr(cls, v: str | IPv4Address | None) -> IPv4Address | None:
        """
        Convert string values to IPv4Address objects.

        Handles various input formats:

        - Valid IPv4 address strings (e.g., "192.168.1.1")
        - Empty strings (converted to None)
        - None values (returned as None)
        - Already parsed IPv4Address objects

        Args:
            v: The IP address value to parse, can be a string, IPv4Address, or None.

        Returns:
            The parsed IPv4Address object, or None if the input was empty/None.

        Raises:
            ValueError: If the string cannot be converted to a valid IPv4 address.

        """
        if v is None:
            return None

        if isinstance(v, IPv4Address):
            return v

        if isinstance(v, str):
            # Handle empty strings
            if not v.strip():
                return None

            try:
                return IPv4Address(v)
            except ValueError as e:
                msg = f"Invalid IPv4 address: {v}"
                raise ValueError(msg) from e

        msg = f"Invalid value type for IP address: {type(v)}"
        raise ValueError(msg)


class System(BaseModel):
    """
    System model representing overall system connectivity status.

    This model provides a high-level view of the system's network connectivity,
    including internet access status and SMS communication capabilities.

    This is part of the ``Command=Get_Comm`` response in :py:class:`GetCommResponse`.
    """

    interface: str | None = Field(
        None,
        description="The name of the primary interface used to reach the internet",
        examples=["wan", "cell", "sta0"],
    )
    internet: str | None = Field(
        None,
        description=(
            "Can the primary interface reach the internet? Valid values are "
            "``up`` and ``down``"
        ),
        examples=["up", "down"],
    )
    sms: str | None = Field(
        None,
        description=(
            "Whether SMS is available. Valid values are ``reachable`` and "
            "``unreachable``."
        ),
        examples=["reachable", "unreachable"],
    )


class NetworkStatus(BaseModel):
    #: The list of network interfaces.
    interfaces: list[Interface] | None = None
    #: The system information.
    system: System | None = None
    ts: str | None = Field(
        None, description="the system timestamp", examples=["1575501242"]
    )


class GetCommResponse(BaseModel):
    """
    Response model for the ``Command=Get_Comm`` API endpoint.

    This model encapsulates information about all network interfaces in the system,
    the overall system connectivity status, and a timestamp for when the information
    was collected.
    """

    result: str = Field(..., examples=["success"])
    networkstatus: NetworkStatus
