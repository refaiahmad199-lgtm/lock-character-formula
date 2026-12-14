"""Entry: a dense formula for keeping one animated character identical across scenes."""

import os
import sys
from pathlib import Path

# Ordered pipeline, each step feeding the next: reference sheet -> verbatim
# identity anchors -> shot template -> seed/ref continuity -> voice/lip-sync
# after picture lock -> overlay QC -> troubleshooting that ends on the rule
# that drift is rejected, never accepted as close enough.
TEXT = (
    "LOCK: 1) Reference sheet: front/side/back/3-4, neutral + 6 expressions, "
    "outfit, palette hex, props. 2) Identity anchors, repeated verbatim: "
    "face shape, hair, eyes, mark, outfit, colors, proportions. 3) Shot "
    "template: '[anchors], same character as @ref, [action], [setting], "
    "[camera], [light], [style], no redesign.' 4) Continuity: reuse "
    "seed/character ref and the prior shot's last frame; fix model, aspect, "
    "settings; change one variable per take. 5) Voice: same voice ID, lines "
    "timed to beats, lip-sync after picture lock, mouth closed when silent. "
    "6) QC: overlay ref at 50%, check hair/mark/outfit/hands, reject drift. "
    "Fix drift: strengthen anchors, simplify angle/action, regenerate from "
    "an approved frame — never accept 'close enough.'"
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(TEXT + "\n", encoding="utf-8")
    entry.chmod(0o644)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
