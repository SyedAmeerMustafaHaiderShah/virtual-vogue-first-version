from typing import Literal, Optional
from pydantic import BaseModel, Field


# ---------------------------------------------------------
# Body Geometry & Metrics
# ---------------------------------------------------------

class FemaleMetrics(BaseModel):
    body_type: Literal["body_type_1", "body_type_2", "body_type_3"]
    height_category: Literal["small", "medium", "tall"]
    height_value: str = Field(default="Average height", description="e.g. 5'4\" or 163 cm")
    shoulder_width: Literal["narrow", "average", "broad"] = "average"
    bust_fullness: Literal["petite", "moderate", "full"] = "moderate"
    waist_width: Literal["slender", "moderate", "broad"] = "moderate"
    abdominal_fullness: Literal["flat", "soft", "rounded"] = "soft"
    hip_width: Literal["slim", "balanced", "broad"] = "balanced"
    arm_fullness: Literal["slim", "average", "full"] = "average"
    skin_tone: Literal["fair", "wheatish", "medium", "dusky", "deep"] = "wheatish"
    user_notes: Optional[str] = Field(default=None, max_length=300)


class MaleMetrics(BaseModel):
    body_type: Literal["body_type_1", "body_type_2", "body_type_3"]
    height_category: Literal["small", "medium", "tall"]
    height_value: str = Field(default="Average height", description="e.g. 5'10\" or 178 cm")
    shoulder_width: Literal["narrow", "average", "broad"] = "broad"
    chest_fullness: Literal["flat", "moderate", "athletic", "broad"] = "moderate"
    waist_width: Literal["slender", "moderate", "broad"] = "moderate"
    abdominal_fullness: Literal["flat", "soft", "rounded"] = "flat"
    leg_proportions: Literal["slim", "balanced", "full"] = "balanced"
    arm_fullness: Literal["slim", "average", "athletic", "full"] = "average"
    skin_tone: Literal["fair", "wheatish", "medium", "dusky", "deep"] = "wheatish"
    beard_style: Literal["clean_shaven", "light_stubble", "trimmed_beard", "full_beard"] = "clean_shaven"
    user_notes: Optional[str] = Field(default=None, max_length=300)


# ---------------------------------------------------------
# Garment Specifications (Passed by caller)
# ---------------------------------------------------------

class GarmentDetails(BaseModel):
    garment_name: str = Field(..., min_length=2, description="e.g. Embroidered Lawn Kurta")
    garment_category: str = Field(default="South Asian Eastern Wear", description="Kurta, Sherwani, Lehenga, etc.")
    garment_colors: str = Field(..., description="e.g. Emerald Green with Gold accents")
    garment_fabric: str = Field(..., description="e.g. Pure Lawn, Raw Silk, Chiffon")
    garment_embroidery: Optional[str] = Field(default="None", description="Zari, Tilla, Threadwork, etc.")
    dupatta_styling: Optional[str] = Field(default=None, description="Female only: drape style")
    collar_and_button_details: Optional[str] = Field(default=None, description="Male only: band collar, placket")
    trouser_details: Optional[str] = Field(default=None, description="Shalwar, straight trousers, churidar")


# ---------------------------------------------------------
# Try-On Options & Output Response
# ---------------------------------------------------------

class TryOnOptions(BaseModel):
    pose: Literal["front", "right", "left", "back"] = "front"
    scene_background: str = Field(
        default="clean professional studio background with neutral tones",
        description="Scene description or setting"
    )


class TryOnResponse(BaseModel):
    status: Literal["completed", "failed"]
    result_image_url: Optional[str] = None
    notes: Optional[str] = None