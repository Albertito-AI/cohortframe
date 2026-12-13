"""Review a CohortFrame v1 scene list against an editor's reading pace."""

import math
from decimal import Decimal

DESCRIPTION = (
    "Find rushed title cards and redistribute frames at your chosen words per "
    "minute. Supply fps and scenes from a v1 brief. Run validate for layout."
)
SCHEMA = {
    "type": "object",
    "required": ["fps", "scenes", "words_per_minute"],
    "additionalProperties": False,
    "properties": {
        "fps": {"type": "integer", "minimum": 1, "maximum": 30},
        "words_per_minute": {"type": "integer", "minimum": 1, "maximum": 1000},
        "scenes": {
            "type": "array", "minItems": 1, "maxItems": 12,
            "items": {
                "type": "object",
                "required": ["id", "title", "duration"],
                "additionalProperties": False,
                "properties": {
                    "id": {"type": "string", "minLength": 1, "maxLength": 64},
                    "title": {"type": "string", "minLength": 1, "maxLength": 160},
                    "subtitle": {"type": "string", "maxLength": 280},
                    "color": {"type": "string", "maxLength": 7},
                    "duration": {"type": "number", "minimum": 0, "maximum": 60},
                },
            },
        },
    },
}
EXAMPLE = {
    "fps": 24, "words_per_minute": 120,
    "scenes": [
        {"id": "intro", "title": "Who checked the first draft?", "duration": 1},
        {"id": "end", "title": "Discussion", "duration": 4},
    ],
}


def analyse(data: dict) -> dict:
    fps, pace = data["fps"], data["words_per_minute"]
    scenes = data["scenes"]
    if len({scene["id"] for scene in scenes}) != len(scenes):
        raise ValueError("Each scene needs a different id.")
    rows = []
    for scene in scenes:
        seconds = scene["duration"]
        if seconds * fps < 1 - 1e-9 or not scene["title"].strip():
            raise ValueError("Supply a visible title and at least one frame per scene.")
        # Match src/cohortframe/models.py, including nearest-frame ties.
        frames = max(1, math.floor(seconds * fps + 0.5))
        words = len(scene["title"].split()) + len(scene.get("subtitle", "").split())
        needed = (words * 60 * fps + pace - 1) // pace
        rows.append({"id": scene["id"], "words": words, "frames": frames,
                     "minimum_frames": needed, "short_by": max(0, needed - frames)})
    total = sum(row["frames"] for row in rows)
    minimum = sum(row["minimum_frames"] for row in rows)
    limit = 60 * fps
    result = {
        "scenes": rows, "original_frames": total, "minimum_total_frames": minimum,
        "original_exceeds_limit": total > limit or sum(
            Decimal(str(s["duration"])) for s in scenes
        ) > 60,
        "basis": "Whitespace-separated words, including subtitles. Check layout and pacing manually.",
    }
    if minimum > limit:
        return {**result, "action": "shorten_text_or_split_project",
                "over_by_frames": minimum - limit}

    # Preserve sequence and total running time where feasible. Take surplus
    # from the most generously timed cards first, never below their minimum.
    target = min(limit, max(minimum, total))
    for row in rows:
        row["suggested_frames"] = max(row["frames"], row["minimum_frames"])
    deficit = sum(row["suggested_frames"] for row in rows) - target
    for row in sorted(rows, key=lambda r: r["frames"] - r["minimum_frames"], reverse=True):
        reduction = min(deficit, row["suggested_frames"] - row["minimum_frames"])
        row["suggested_frames"] -= reduction
        deficit -= reduction
    return {**result, "action": "review_frame_plan", "suggested_total_frames": target,
            "additional_frames": max(0, target - total)}
