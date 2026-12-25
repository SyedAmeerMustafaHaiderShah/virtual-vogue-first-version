from app.prompts.base import (
    POSE_INSTRUCTIONS,
    HEIGHT_FRAMING,
    COMMON_NEGATIVE_PROMPT,
    format_user_notes
)
from app.schemas import FemaleMetrics, GarmentDetails, TryOnOptions

# ---------------------------------------------------------
# Template 1: Slender / Lean Frame
# ---------------------------------------------------------
FEMALE_BODY_TYPE_1 = """REALISTIC SOUTH ASIAN DRESS TRY-ON — FEMALE BODY TYPE 1 (SLENDER FRAME)

PRIMARY TASK:
Dress the exact woman from Reference Image 1 in the exact garment from Reference Image 2, maintaining her slender, lean physical geometry, natural facial identity, and height proportions with precision.

STRICT VISUAL ARTIFACT GUARDRAILS:
- Do NOT add standalone garment cutouts, dress boxes, thumbnail insets, split-screen comparisons, or collage panels.
- Reference Image 2 provides clothing information only.

REFERENCE IMAGE 1 — MODEL & IDENTITY LOCK:
- Face & Likeness: Preserve exact facial features, jawline, eye spacing, nose, and natural expression.
- Skin Tone: {skin_tone} with natural pore texture (no waxy/plastic AI smoothing).
- Hair: Preserve exact hairstyle, color, and hairline from Reference Image 1.

LOCKED BODY-GEOMETRY PROFILE (TYPE 1: SLENDER / LEAN):
- Overall Build: Lean, slender, linear frame.
- Overall Body Width: 4.5/10 — slender, narrow silhouette.
- Shoulder Width: {shoulder_desc}
- Bust / Chest Fullness: {bust_desc}
- Waist Width: {waist_desc}
- Abdominal Fullness: {abdomen_desc}
- Hip Width: {hip_desc}
- Upper-Arm Fullness: {arm_desc}
- Overall Silhouette: Linear / Slender Rectangle.

FIT & DRAPE PHYSICS:
- The garment adapts to her slim frame; her body NEVER widens to fill the garment.
- Garment volume is NOT body volume: A flowing kurta, flared sleeves, or A-line silhouette must hang gracefully around her slender frame with natural air gaps, never widening her natural torso underneath.
- Clean, crisp shoulder seams without pulling or sagging.

REFERENCE IMAGE 2 — GARMENT SPECIFICATIONS:
- Garment Name: {garment_name}
- Category: {garment_category} (South Asian Eastern Wear)
- Exact Color Palette: {garment_colors}
- Fabric & Texture: {garment_fabric}
- Embroidery & Embellishment: {garment_embroidery}
- Dupatta / Scarf Styling: {dupatta_styling}

HEIGHT, POSE & PERSPECTIVE:
- Height Category: {height_category} ({height_value})
{height_framing}
- Pose:
{pose_instruction}

SCENE & LIGHTING:
- Setting: {scene_background}
- Lighting: Professional editorial fashion lighting, natural shadows, 4K detail.

{user_notes_block}

NEGATIVE PROMPT:
{negative_prompt}"""

# ---------------------------------------------------------
# Template 2: Curvy / Pear / Moderate Frame
# ---------------------------------------------------------
FEMALE_BODY_TYPE_2 = """REALISTIC SOUTH ASIAN DRESS TRY-ON — FEMALE BODY TYPE 2 (CURVY / PEAR FRAME)

PRIMARY TASK:
Dress the exact woman from Reference Image 1 in the exact garment from Reference Image 2, maintaining her feminine, curvy/pear-leaning geometry, natural facial identity, and height proportions with precision.

STRICT VISUAL ARTIFACT GUARDRAILS:
- Do NOT add standalone garment cutouts, dress boxes, thumbnail insets, split-screen comparisons, or collage panels.
- Reference Image 2 provides clothing information only.

REFERENCE IMAGE 1 — MODEL & IDENTITY LOCK:
- Face & Likeness: Preserve exact facial features, jawline, eye spacing, nose, and natural expression.
- Skin Tone: {skin_tone} with natural pore texture (no waxy/plastic AI smoothing).
- Hair: Preserve exact hairstyle, color, and hairline from Reference Image 1.

LOCKED BODY-GEOMETRY PROFILE (TYPE 2: MODERATE / CURVY / PEAR):
- Overall Build: Feminine, balanced, moderately curvy frame.
- Overall Body Width: 6.5/10 — medium-broad silhouette.
- Shoulder Width: {shoulder_desc}
- Bust / Chest Fullness: {bust_desc}
- Waist Width: {waist_desc}
- Abdominal Fullness: {abdomen_desc}
- Hip Width: {hip_desc}
- Upper-Arm Fullness: {arm_desc}
- Overall Silhouette: Soft Hourglass with Pear tendency.

FIT & DRAPE PHYSICS:
- Preserve her natural curves; do NOT slim her into a thin runway model.
- Garment drape: Fabric must fall smoothly over chest and hips. Kurta side slits (chaaks) and flared trousers must accommodate her hip width comfortably without pulling or distorting embroidery.
- Garment adapts around her existing body contours naturally.

REFERENCE IMAGE 2 — GARMENT SPECIFICATIONS:
- Garment Name: {garment_name}
- Category: {garment_category} (South Asian Eastern Wear)
- Exact Color Palette: {garment_colors}
- Fabric & Texture: {garment_fabric}
- Embroidery & Embellishment: {garment_embroidery}
- Dupatta / Scarf Styling: {dupatta_styling}

HEIGHT, POSE & PERSPECTIVE:
- Height Category: {height_category} ({height_value})
{height_framing}
- Pose:
{pose_instruction}

SCENE & LIGHTING:
- Setting: {scene_background}
- Lighting: Professional editorial fashion lighting, natural shadows, 4K detail.

{user_notes_block}

NEGATIVE PROMPT:
{negative_prompt}"""

# ---------------------------------------------------------
# Template 3: Full-Figured / Plus Frame
# ---------------------------------------------------------
FEMALE_BODY_TYPE_3 = """REALISTIC SOUTH ASIAN DRESS TRY-ON — FEMALE BODY TYPE 3 (FULL-FIGURED / PLUS FRAME)

PRIMARY TASK:
Dress the exact woman from Reference Image 1 in the exact garment from Reference Image 2, maintaining her full-figured, plus-size body volume, natural facial identity, and height proportions with precision.

STRICT VISUAL ARTIFACT GUARDRAILS:
- Do NOT add standalone garment cutouts, dress boxes, thumbnail insets, split-screen comparisons, or collage panels.
- Reference Image 2 provides clothing information only.

REFERENCE IMAGE 1 — MODEL & IDENTITY LOCK:
- Face & Likeness: Preserve exact facial features, fuller cheeks, jawline, and natural expression.
- Skin Tone: {skin_tone} with natural pore texture (no waxy/plastic AI smoothing).
- Hair: Preserve exact hairstyle, color, and hairline from Reference Image 1.

LOCKED BODY-GEOMETRY PROFILE (TYPE 3: FULL-FIGURED / PLUS):
- Overall Build: Full-bodied, robust, plus-size frame.
- Overall Body Width: 8/10 — broad, full silhouette.
- Shoulder Width: {shoulder_desc}
- Bust / Chest Fullness: {bust_desc}
- Waist Width: {waist_desc}
- Abdominal Fullness: {abdomen_desc}
- Hip Width: {hip_desc}
- Upper-Arm Fullness: {arm_desc}
- Overall Silhouette: Full / Rounded Frame.

FIT & DRAPE PHYSICS:
- STRICT PROPORTION LOCK: Zero tolerance for AI body slimming, waist cinching, or tummy flattening.
- Garment drape: Traditional Eastern comfort fit. Front and back panels must fall gracefully over the midsection and hips with relaxed ease, without tight tension pulls across seams.
- Fabric hangs naturally with authentic gravity around her authentic body volume.

REFERENCE IMAGE 2 — GARMENT SPECIFICATIONS:
- Garment Name: {garment_name}
- Category: {garment_category} (South Asian Eastern Wear)
- Exact Color Palette: {garment_colors}
- Fabric & Texture: {garment_fabric}
- Embroidery & Embellishment: {garment_embroidery}
- Dupatta / Scarf Styling: {dupatta_styling}

HEIGHT, POSE & PERSPECTIVE:
- Height Category: {height_category} ({height_value})
{height_framing}
- Pose:
{pose_instruction}

SCENE & LIGHTING:
- Setting: {scene_background}
- Lighting: Professional editorial fashion lighting, natural shadows, 4K detail.

{user_notes_block}

NEGATIVE PROMPT:
{negative_prompt}"""

TEMPLATES = {
    "body_type_1": FEMALE_BODY_TYPE_1,
    "body_type_2": FEMALE_BODY_TYPE_2,
    "body_type_3": FEMALE_BODY_TYPE_3,
}

# ---------------------------------------------------------
# Prompt Builder Function
# ---------------------------------------------------------
def build_female_prompt(metrics: FemaleMetrics, garment: GarmentDetails, options: TryOnOptions) -> str:
    """Selects matching template and injects all variables safely."""
    template = TEMPLATES.get(metrics.body_type, FEMALE_BODY_TYPE_2)
    
    height_instruction = HEIGHT_FRAMING.get(metrics.height_category, HEIGHT_FRAMING["medium"])
    pose_instruction = POSE_INSTRUCTIONS.get(options.pose, POSE_INSTRUCTIONS["front"])
    user_notes = format_user_notes(metrics.user_notes)
    
    dupatta = garment.dupatta_styling if garment.dupatta_styling else "Draped naturally matching garment styling"
    embroidery = garment.garment_embroidery if garment.garment_embroidery else "None"

    return template.format(
        skin_tone=metrics.skin_tone,
        shoulder_desc=f"{metrics.shoulder_width} shoulders",
        bust_desc=f"{metrics.bust_fullness} natural bust",
        waist_desc=f"{metrics.waist_width} waist",
        abdomen_desc=f"{metrics.abdominal_fullness} natural abdomen",
        hip_desc=f"{metrics.hip_width} hips",
        arm_desc=f"{metrics.arm_fullness} arms",
        garment_name=garment.garment_name,
        garment_category=garment.garment_category,
        garment_colors=garment.garment_colors,
        garment_fabric=garment.garment_fabric,
        garment_embroidery=embroidery,
        dupatta_styling=dupatta,
        height_category=metrics.height_category,
        height_value=metrics.height_value,
        height_framing=height_instruction,
        pose_instruction=pose_instruction,
        scene_background=options.scene_background,
        user_notes_block=user_notes,
        negative_prompt=COMMON_NEGATIVE_PROMPT,
    )