"""Command codes for the Edifier S1000W remote (model RCS1000W)."""

from enum import IntEnum, unique

from ...commands import Command
from ...commands.nec import NECCommand


@unique
class EdifierS1000WCode(IntEnum):
    """Edifier S1000W remote IR command codes."""

    POWER = 0xC2
    MUTE = 0x02
    VOLUME_UP = 0x32
    VOLUME_DOWN = 0xE8
    LINE1 = 0x48
    LINE2 = 0x8A
    WIFI = 0x68
    OPT = 0xB1
    COAX = 0x30
    BLUETOOTH = 0xAA
    PLAY_PAUSE = 0x0A
    PREVIOUS = 0x2A
    NEXT = 0xC8

    def to_command(self, repeat_count: int = 0) -> Command:
        """Build an NECCommand."""
        return NECCommand(address=0xE708, command=self.value, repeat_count=repeat_count)
