from typing import Literal, Optional
from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.schemas import MaleMetrics, GarmentDetails, TryOnOptions, TryOnResponse
from app.services.tryon_service import process_male_tryon

router = APIRouter(prefix="/male", tags=["Male Virtual Try-On"])


@router.post("/tryon", response_model=TryOnResponse)
async def male_tryon(
    # Image Uploads
    person_image: UploadFile = File(..., description="User reference photo"),
    garment_image: UploadFile = File(..., description="Menswear reference photo"),

    # Body Geometry & Proportions (3x3 Matrix)
    body_type: Literal["body_type_1", "body_type_2", "body_type_3"] = Form(
        "body_type_2", description="Type 1: Slender, Type 2: Athletic/Broad, Type 3: Robust"
    ),
    height_category: Literal["small", "medium", "tall"] = Form(
        "medium", description="small (<5'7\"), medium (5'7\"-5'11\"), tall (>5'11\")"
    ),
    height_value: str = Form("5'10\" / 178 cm", description="Exact height display string"),
    shoulder_width: Literal["narrow", "average", "broad"] = Form("broad"),
    chest_fullness: Literal["flat", "moderate", "athletic", "broad"] = Form("moderate"),
    waist_width: Literal["slender", "moderate", "broad"] = Form("moderate"),
    abdominal_fullness: Literal["flat", "soft", "rounded"] = Form("flat"),
    leg_proportions: Literal["slim", "balanced", "full"] = Form("balanced"),
    arm_fullness: Literal["slim", "average", "athletic", "full"] = Form("average"),
    skin_tone: Literal["fair", "wheatish", "medium", "dusky", "deep"] = Form("wheatish"),
    beard_style: Literal["clean_shaven", "light_stubble", "trimmed_beard", "full_beard"] = Form("clean_shaven"),
    user_notes: Optional[str] = Form(None, description="Optional styling notes"),

    # Garment Details
    garment_name: str = Form("Raw Silk Embroidered Kurta", description="Garment name"),
    garment_category: str = Form("South Asian Eastern Menswear", description="Kurta, Sherwani, Waistcoat, etc."),
    garment_colors: str = Form("Ivory White with Gold Accents", description="Main colors"),
    garment_fabric: str = Form("Raw Silk", description="Raw Silk, Cotton, Jamawar, etc."),
    garment_embroidery: Optional[str] = Form("None", description="Neckline/placket threadwork"),
    collar_and_button_details: Optional[str] = Form("Traditional band collar with metallic buttons"),
    trouser_details: Optional[str] = Form("Matching white straight-cut trousers"),

    # Try-On Options
    pose: Literal["front", "right", "left", "back"] = Form("front", description="Camera pose"),
    scene_background: str = Form(
        "clean professional studio background with neutral tones",
        description="Scene backdrop description"
    )
) -> TryOnResponse:
    """
    Accepts male model image, menswear garment image, and body geometry parameters.
    Builds the matching menswear prompt and generates a photorealistic virtual try-on.
    """
    try:
        person_bytes = await person_image.read()
        garment_bytes = await garment_image.read()

        metrics = MaleMetrics(
            body_type=body_type,
            height_category=height_category,
            height_value=height_value,
            shoulder_width=shoulder_width,
            chest_fullness=chest_fullness,
            waist_width=waist_width,
            abdominal_fullness=abdominal_fullness,
            leg_proportions=leg_proportions,
            arm_fullness=arm_fullness,
            skin_tone=skin_tone,
            beard_style=beard_style,
            user_notes=user_notes,
        )

        garment = GarmentDetails(
            garment_name=garment_name,
            garment_category=garment_category,
            garment_colors=garment_colors,
            garment_fabric=garment_fabric,
            garment_embroidery=garment_embroidery,
            collar_and_button_details=collar_and_button_details,
            trouser_details=trouser_details,
        )

        options = TryOnOptions(
            pose=pose,
            scene_background=scene_background,
        )

        return await process_male_tryon(
            person_image_bytes=person_bytes,
            garment_image_bytes=garment_bytes,
            metrics=metrics,
            garment=garment,
            options=options,
        )

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Internal try-on error: {str(exc)}") from exc