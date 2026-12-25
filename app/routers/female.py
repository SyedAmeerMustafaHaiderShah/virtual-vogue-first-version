from typing import Literal, Optional
from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.schemas import FemaleMetrics, GarmentDetails, TryOnOptions, TryOnResponse
from app.services.tryon_service import process_female_tryon

router = APIRouter(prefix="/female", tags=["Female Virtual Try-On"])


@router.post("/tryon", response_model=TryOnResponse)
async def female_tryon(
    # Image Uploads
    person_image: UploadFile = File(..., description="User reference photo"),
    garment_image: UploadFile = File(..., description="Dress reference photo"),

    # Body Geometry & Proportions (3x3 Matrix)
    body_type: Literal["body_type_1", "body_type_2", "body_type_3"] = Form(
        "body_type_2", description="Type 1: Slender, Type 2: Curvy/Pear, Type 3: Plus"
    ),
    height_category: Literal["small", "medium", "tall"] = Form(
        "medium", description="small (<5'2\"), medium (5'2\"-5'6\"), tall (>5'6\")"
    ),
    height_value: str = Form("5'4\" / 163 cm", description="Exact height display string"),
    shoulder_width: Literal["narrow", "average", "broad"] = Form("average"),
    bust_fullness: Literal["petite", "moderate", "full"] = Form("moderate"),
    waist_width: Literal["slender", "moderate", "broad"] = Form("moderate"),
    abdominal_fullness: Literal["flat", "soft", "rounded"] = Form("soft"),
    hip_width: Literal["slim", "balanced", "broad"] = Form("balanced"),
    arm_fullness: Literal["slim", "average", "full"] = Form("average"),
    skin_tone: Literal["fair", "wheatish", "medium", "dusky", "deep"] = Form("wheatish"),
    user_notes: Optional[str] = Form(None, description="Optional styling or posture notes"),

    # Garment Details
    garment_name: str = Form("Embroidered Lawn Kurta", description="Garment name"),
    garment_category: str = Form("South Asian Eastern Wear", description="Kurta, Anarkali, Lehenga, etc."),
    garment_colors: str = Form("Emerald Green with Gold", description="Main colors"),
    garment_fabric: str = Form("Pure Lawn", description="Lawn, Silk, Chiffon, etc."),
    garment_embroidery: Optional[str] = Form("None", description="Zari, Tilla, Threadwork, etc."),
    dupatta_styling: Optional[str] = Form(None, description="Drape styling for dupatta"),

    # Try-On Options
    pose: Literal["front", "right", "left", "back"] = Form("front", description="Camera pose"),
    scene_background: str = Form(
        "clean professional studio background with neutral tones",
        description="Scene backdrop description"
    )
) -> TryOnResponse:
    """
    Accepts female model image, garment image, and body geometry parameters.
    Builds the matching prompt and generates a photorealistic virtual try-on.
    """
    try:
        person_bytes = await person_image.read()
        garment_bytes = await garment_image.read()

        metrics = FemaleMetrics(
            body_type=body_type,
            height_category=height_category,
            height_value=height_value,
            shoulder_width=shoulder_width,
            bust_fullness=bust_fullness,
            waist_width=waist_width,
            abdominal_fullness=abdominal_fullness,
            hip_width=hip_width,
            arm_fullness=arm_fullness,
            skin_tone=skin_tone,
            user_notes=user_notes,
        )

        garment = GarmentDetails(
            garment_name=garment_name,
            garment_category=garment_category,
            garment_colors=garment_colors,
            garment_fabric=garment_fabric,
            garment_embroidery=garment_embroidery,
            dupatta_styling=dupatta_styling,
        )

        options = TryOnOptions(
            pose=pose,
            scene_background=scene_background,
        )

        return await process_female_tryon(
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