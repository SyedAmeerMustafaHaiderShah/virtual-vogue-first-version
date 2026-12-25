from typing import Optional

# ---------------------------------------------------------
# Common Poses (front, right, left, back)
# ---------------------------------------------------------
POSE_INSTRUCTIONS = {
    "front": """FRONT POSE:
The subject faces directly toward the camera, standing upright with shoulders naturally level, arms relaxed at sides, hands visible and relaxed, and feet naturally grounded. Full body from head to feet visible.""",

    "right": """RIGHT THREE-QUARTER POSE:
The same subject turned approximately 35 to 45 degrees toward her/his own right side. Genuine perspective change, not mirrored. Preserve all garment details, embroidery, buttons, and identity across this angle.""",

    "left": """LEFT THREE-QUARTER POSE:
The same subject turned approximately 35 to 45 degrees toward her/his own left side. Genuine perspective change, not mirrored. Preserve all garment details, embroidery, buttons, and identity across this angle.""",

    "back": """BACK POSE:
The subject turned genuinely away from the camera, displaying the rear view of the garment, shoulders, and hair. True rear perspective, showing correct garment hemline, rear neckline, and fabric drape."""
}

# ---------------------------------------------------------
# Height & Camera Perspective Framing
# ---------------------------------------------------------
HEIGHT_FRAMING = {
    "small": "- Camera Perspective & Framing: Petite height stature. Camera positioned at natural waist-height angled slightly upward to flatter and elongate vertical lines. Kurta/garment hemline falls proportionally relative to calves/knees without dragging.",
    "medium": "- Camera Perspective & Framing: Balanced average height stature. Direct eye-level camera framing with standard editorial fashion proportions.",
    "tall": "- Camera Perspective & Framing: Tall, elongated stature. Wide-angle lens framing with generous vertical headroom. Kurta hemline and trouser breaks reflect long vertical proportions naturally."
}

# ---------------------------------------------------------
# Common Negative Prompt (Strict artifact & identity protection)
# ---------------------------------------------------------
COMMON_NEGATIVE_PROMPT = (
    "different person, face drift, identity loss, beauty filter, plastic waxy skin, "
    "anime, 3d render, illustration, CGI, automatic body slimming, artificial hourglass figure, "
    "cinched corseted waist, enlarged cleavage, flattened natural abdomen, enlarged hips, "
    "heavy stocky widening, tall person made short, short person made heavy, changed skin tone, "
    "changed ethnicity, changed age, wrong garment, garment redesign, invented embroidery, "
    "missing dupatta, altered neckline, standalone dress image, dress placeholder, garment box, "
    "product inset, thumbnail inset, duplicate garment, collage, side panel, deformed hands, "
    "extra fingers, missing fingers, fused fingers, blurry face, cropped head, cropped feet."
)

# ---------------------------------------------------------
# User Notes Sanitizer (Prevents crashes & empty lines)
# ---------------------------------------------------------
def format_user_notes(notes: Optional[str]) -> str:
    """Sanitizes user notes and safely formats them into prompt block."""
    if not notes or not notes.strip():
        return ""
    # Escape curly braces to prevent string formatting crashes
    clean_notes = notes.strip().replace("{", "{{").replace("}", "}}")
    return f"ADDITIONAL USER-SPECIFIC DETAILS:\n- {clean_notes}"