"""Build full-size URLs for a user's global AND per-server avatar/banner.

Discord users can set a different avatar and banner per server, and those
are only visible on that server. Full-size images (size=4096) make small
text readable. Fill in the hashes from the API (bot: GET /guilds/{g}/members/{u}
gives the member's avatar/banner; GET /users/{u} gives the global ones).
"""
import sys

CDN = "https://cdn.discordapp.com"


def ext(h):
    return "gif" if h and h.startswith("a_") else "png"


def urls(user_id, guild_id=None, avatar=None, banner=None, member_avatar=None, member_banner=None):
    out = {}
    if avatar:
        out["global avatar"] = f"{CDN}/avatars/{user_id}/{avatar}.{ext(avatar)}?size=4096"
    if banner:
        out["global banner"] = f"{CDN}/banners/{user_id}/{banner}.{ext(banner)}?size=4096"
    if guild_id and member_avatar:
        out["server avatar"] = f"{CDN}/guilds/{guild_id}/users/{user_id}/avatars/{member_avatar}.{ext(member_avatar)}?size=4096"
    if guild_id and member_banner:
        out["server banner"] = f"{CDN}/guilds/{guild_id}/users/{user_id}/banners/{member_banner}.{ext(member_banner)}?size=4096"
    return out


if __name__ == "__main__":
    # usage: user_id guild_id avatar banner member_avatar member_banner (use - for none)
    args = [None if a == "-" else a for a in sys.argv[1:]] + [None] * 6
    for k, v in urls(*args[:6]).items():
        print(f"{k:14} {v}")
