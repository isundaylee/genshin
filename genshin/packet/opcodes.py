import enum


class Opcode(enum.IntEnum):
    # Cmd IDs change every version.  Only the messages the importer actually
    # parses need a valid value here; see .claude/skills/version-upgrade/.
    PlayerLoginReq = 5014
    WorldPlayerRTTNotify = 23697
    PlayerStoreNotify = 25494
    AvatarDataNotify = 22826

    # Unmapped: these messages are not in the proto set (dropped in 5.2), so
    # there is nothing to decode them with.  -1 never matches a raw opcode.
    SceneEntityDisappearNotify = -1
    SceneEntityAppearNotify = -1
    UnionCmdNotify = -1
