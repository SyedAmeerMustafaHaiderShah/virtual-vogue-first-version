from app.prompts.base import (
    POSE_INSTRUCTIONS,
    HEIGHT_FRAMING,
    COMMON_NEGATIVE_PROMPT,
    format_user_notes
)
from app.schemas import MaleMetrics, GarmentDetails, TryOnOptions

# ---------------------------------------------------------
# Template 1: Slender / Lean Build
# ---------------------------------------------------------
MALE_BODY_TYPE_1 = """REALISTIC SOUTH ASIAN MENSWEAR TRY-ON — MALE BODY TYPE 1 (SLENDER / LEAN BUILD)

PRIMARY TASK:
Dress the exact man from Reference Image 1 in the exact menswear garment from Reference Image 2, maintaining his lean, slender physical geometry, facial identity, facial hair, and height proportions with precision.

STRICT VISUAL ARTIFACT GUARDRAILS:
- Do NOT add standalone garment images, kurta cutouts, thumbnail insets, split screens, or collages.
- Reference Image 2 provides clothing information only.

REFERENCE IMAGE 1 — MODEL & IDENTITY LOCK:
- Face & Likeness: Preserve exact masculine features, jawline, eye spacing, and nose.
- Facial Hair: {beard_spec} (preserve exact stubble, beard shape, or clean-shaven look from Reference Image 1).
- Skin Tone: {skin_tone} with natural skin texture (no waxy/CGI skin).
- Hair: Preserve exact haircut, hair color, and hairline.

LOCKED BODY-GEOMETRY PROFILE (MALE TYPE 1: LEAN / SLENDER):
- Overall Build: Lean, slender, linear frame.
- Overall Body Width: 4.5/10 — lean, narrow silhouette.
- Shoulder Width: {shoulder_desc}
- Chest / Torso Fullness: {chest_desc}
- Waist / Midsection Width: {waist_desc}
- Abdominal Fullness: {abdomen_desc}
- Leg / Thigh Proportions: {leg_desc}
- Arm / Bicep Fullness: {arm_desc}
- Overall Silhouette: Linear / Slender Rectangle.

FIT & DRAPE PHYSICS:
- The garment adapts to his lean frame; do NOT artificially muscularize or widen him.
- Tailoring fit: Kurta/kameez must sit crisp along the collar and shoulder yoke, falling cleanly along the torso with tailored elegance and straight lines.
- Shalwar or pajama must drape naturally along slender leg proportions.

REFERENCE IMAGE 2 — GARMENT SPECIFICATIONS:
- Garment Name: {garment_name}
- Category: {garment_category} (South Asian Eastern Menswear)
- Exact Color Palette: {garment_colors}
- Fabric & Texture: {garment_fabric}
- Collar & Placket Details: {collar_and_button_details}
- Embroidery / Threadwork: {garment_embroidery}
- Trousers / Shalwar / Pajama: {trouser_details}

HEIGHT, POSE & PERSPECTIVE:
- Height Category: {height_category} ({height_value})
{height_framing}
- Pose:
{pose_instruction}

SCENE & LIGHTING:
- Setting: {scene_background}
- Lighting: Crisp South Asian editorial lighting, natural depth, balanced contrast, 4K texture resolution.

{user_notes_block}

NEGATIVE PROMPT:
{negative_prompt}"""

# ---------------------------------------------------------
# Template 2: Athletic / Broad-Shouldered Build
# ---------------------------------------------------------
MALE_BODY_TYPE_2 = """REALISTIC SOUTH ASIAN MENSWEAR TRY-ON — MALE BODY TYPE 2 (ATHLETIC / BROAD BUILD)

PRIMARY TASK:
Dress the exact man from Reference Image 1 in the exact menswear garment from Reference Image 2, maintaining his athletic, broad-shouldered geometry, facial identity, facial hair, and height proportions with precision.

STRICT VISUAL ARTIFACT GUARDRAILS:
- Do NOT add standalone garment images, kurta cutouts, thumbnail insets, split screens, or collages.
- Reference Image 2 provides clothing information only.

REFERENCE IMAGE 1 — MODEL & IDENTITY LOCK:
- Face & Likeness: Preserve exact masculine features, strong jawline, eye spacing, and nose.
- Facial Hair: {beard_spec} (preserve exact stubble, beard shape, or clean-shaven look from Reference Image 1).
- Skin Tone: {skin_tone} with natural skin texture (no waxy/CGI skin).
- Hair: Preserve exact haircut, hair color, and hairline.

LOCKED BODY-GEOMETRY PROFILE (MALE TYPE 2: ATHLETIC / BROAD):
- Overall Build: Solid, athletic, broad-shouldered frame.
- Overall Body Width: 6.5/10 — athletic, structured silhouette.
- Shoulder Width: {shoulder_desc}
- Chest / Torso Fullness: {chest_desc}
- Waist / Midsection Width: {waist_desc}
- Abdominal Fullness: {abdomen_desc}
- Leg / Thigh Proportions: {leg_desc}
- Arm / Bicep Fullness: {arm_desc}
- Overall Silhouette: V-Taper / Athletic Inverted Triangle.

FIT & DRAPE PHYSICS:
- Maintain broad shoulder spread and chest volume without comical exaggeration.
- Tailoring fit: Waistcoats or kurtas must sit flat across the broad chest yoke. Sleeves should fit structured around athletic arms with natural seam lines and no fabric bunching.

REFERENCE IMAGE 2 — GARMENT SPECIFICATIONS:
- Garment Name: {garment_name}
- Category: {garment_category} (South Asian Eastern Menswear)
- Exact Color Palette: {garment_colors}
- Fabric & Texture: {garment_fabric}
- Collar & Placket Details: {collar_and_button_details}
- Embroidery / Threadwork: {garment_embroidery}
- Trousers / Shalwar / Pajama: {trouser_details}

HEIGHT, POSE & PERSPECTIVE:
- Height Category: {height_category} ({height_value})
{height_framing}
- Pose:
{pose_instruction}

SCENE & LIGHTING:
- Setting: {scene_background}
- Lighting: Crisp South Asian editorial lighting, natural depth, balanced contrast, 4K texture resolution.

{user_notes_block}

NEGATIVE PROMPT:
{negative_prompt}"""

# ---------------------------------------------------------
# Template 3: Robust / Heavy / Full Midsection Build
# ---------------------------------------------------------
MALE_BODY_TYPE_3 = """REALISTIC SOUTH ASIAN MENSWEAR TRY-ON — MALE BODY TYPE 3 (ROBUST / HEAVY BUILD)

PRIMARY TASK:
Dress the exact man from Reference Image 1 in the exact menswear garment from Reference Image 2, maintaining his robust, heavy build, natural facial identity, facial hair, and height proportions with precision.

STRICT VISUAL ARTIFACT GUARDRAILS:
- Do NOT add standalone garment images, kurta cutouts, thumbnail insets, split screens, or collages.
- Reference Image 2 provides clothing information only.

REFERENCE IMAGE 1 — MODEL & IDENTITY LOCK:
- Face & Likeness: Preserve exact masculine features, fuller jawline/cheeks, eye spacing, and nose.
- Facial Hair: {beard_spec} (preserve exact stubble, beard shape, or clean-shaven look from Reference Image 1).
- Skin Tone: {skin_tone} with natural skin texture (no waxy/CGI skin).
- Hair: Preserve exact haircut, hair color, and hairline.

LOCKED BODY-GEOMETRY PROFILE (MALE TYPE 3: ROBUST / HEAVY):
- Overall Build: Full-bodied, heavy, robust frame.
- Overall Body Width: 8/10 — broad, heavy silhouette.
- Shoulder Width: {shoulder_desc}
- Chest / Torso Fullness: {chest_desc}
- Waist / Midsection Width: {waist_desc}
- Abdominal Fullness: {abdomen_desc}
- Leg / Thigh Proportions: {leg_desc}
- Arm / Bicep Fullness: {arm_desc}
- Overall Silhouette: Robust / Full Frame.

FIT & DRAPE PHYSICS:
- STRICT PROPORTION LOCK: Zero tolerance for AI body slimming or belly flattening. Preserve his true weight and fullness.
- Tailoring fit: Traditional relaxed comfort cut. Kameez/kurta must drape smoothly over the midsection and hips without tight pulling at buttons or chest seams.
- Shalwar or trouser falls generously and comfortably without clinging.

REFERENCE IMAGE 2 — GARMENT SPECIFICATIONS:
- Garment Name: {garment_name}
- Category: {garment_category} (South Asian Eastern Menswear)
- Exact Color Palette: {garment_colors}
- Fabric & Texture: {garment_fabric}
- Collar & Placket Details: {collar_and_button_details}
- Embroidery / Threadwork: {garment_embroidery}
- Trousers / Shalwar / Pajama: {trouser_details}

HEIGHT, POSE & PERSPECTIVE:
- Height Category: {height_category} ({height_value})
{height_framing}
- Pose:
{pose_instruction}

SCENE & LIGHTING:
- Setting: {scene_background}
- Lighting: Crisp South Asian editorial lighting, natural depth, balanced contrast, 4K texture resolution.

{user_notes_block}

NEGATIVE PROMPT:
{negative_prompt}"""

TEMPLATES = {
    "body_type_1": MALE_BODY_TYPE_1,
    "body_type_2": MALE_BODY_TYPE_2,
    "body_type_3": MALE_BODY_TYPE_3,
}

BEARD_MAP = {
    "clean_shaven": "Clean-shaven face (no stubble or beard)",
    "light_stubble": "Light 5-o-clock shadow / subtle stubble",
    "trimmed_beard": "Neatly trimmed and shaped beard",
    "full_beard": "Full natural beard"
}

# ---------------------------------------------------------
# Prompt Builder Function
# ---------------------------------------------------------
def build_male_prompt(metrics: MaleMetrics, garment: GarmentDetails, options: TryOnOptions) -> str:
    """Selects matching male template and injects all variables safely."""
    template = TEMPLATES.get(metrics.body_type, MALE_BODY_TYPE_2)
    
    height_instruction = HEIGHT_FRAMING.get(metrics.height_category, HEIGHT_FRAMING["medium"])
    pose_instruction = POSE_INSTRUCTIONS.get(options.pose, POSE_INSTRUCTIONS["front"])
    beard_desc = BEARD_MAP.get(metrics.beard_style, "Preserve natural facial hair exactly as shown in reference")
    user_notes = format_user_notes(metrics.user_notes)
    
    embroidery = garment.garment_embroidery if garment.garment_embroidery else "None"
    collar = garment.collar_and_button_details if garment.collar_and_button_details else "Traditional band collar with neat placket"
    trouser = garment.trouser_details if garment.trouser_details else "Classic matching shalwar/trousers"

    return template.format(
        skin_tone=metrics.skin_tone,
        beard_spec=beard_desc,
        shoulder_desc=f"{metrics.shoulder_width} shoulders",
        chest_desc=f"{metrics.chest_fullness} chest build",
        waist_desc=f"{metrics.waist_width} midsection",
        abdomen_desc=f"{metrics.abdominal_fullness} abdomen",
        leg_desc=f"{metrics.leg_proportions} leg proportions",
        arm_desc=f"{metrics.arm_fullness} arms",
        garment_name=garment.garment_name,
        garment_category=garment.garment_category,
        garment_colors=garment.garment_colors,
        garment_fabric=garment.garment_fabric,
        collar_and_button_details=collar,
        garment_embroidery=embroidery,
        trouser_details=trouser,
        height_category=metrics.height_category,
        height_value=metrics.height_value,
        height_framing=height_instruction,
        pose_instruction=pose_instruction,
        scene_background=options.scene_background,
        user_notes_block=user_notes,
        negative_prompt=COMMON_NEGATIVE_PROMPT,
    )