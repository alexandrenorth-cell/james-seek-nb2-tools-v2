"""
edit_image_v2.py — Ferramenta de Edição de Imagens (NB2 Edit Exclusivo)
James Seek 2.0 — Maio 2026

ATUALIZAÇÃO: Foco 100% em Nano Banana 2 Edit. GPT Image 2 Edit removido.
Parâmetros novos: num_images, thinking_level, safety_tolerance, system_prompt, enable_web_search.
Resolução fixa em 1K. Upscale apenas sob demanda do Chefe.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from enum import Enum


class AspectRatio(str, Enum):
    SQUARE = "1:1"
    CLASSIC = "3:2"
    STANDARD = "4:3"
    WIDESCREEN = "16:9"
    ULTRAWIDE = "21:9"
    PORTRAIT_CLASSIC = "2:3"
    PORTRAIT_STANDARD = "3:4"
    PORTRAIT_MOBILE = "4:5"
    VERTICAL = "9:16"
    PANORAMA = "4:1"
    ULTRA_PANORAMA = "8:1"
    VERTICAL_ULTRA = "1:4"
    VERTICAL_PANORAMA = "1:8"
    CINEMATIC = "5:4"

class ThinkingLevel(str, Enum):
    MINIMAL = "minimal"
    HIGH = "high"

class SafetyTolerance(str, Enum):
    LEVEL_1 = "1"
    LEVEL_2 = "2"
    LEVEL_3 = "3"
    LEVEL_4 = "4"
    LEVEL_5 = "5"
    LEVEL_6 = "6"


class EditImageParams(BaseModel):
    """Edição de imagens com Nano Banana 2 Edit. Suporta até 14 imagens de referência."""
    
    prompt: str = Field(
        ...,
        description="Descrição do que deve ser feito na imagem. Ex: 'Adicione um capacete vermelho ao piloto'"
    )
    image_urls: List[str] = Field(
        ..., min_length=1, max_length=14,
        description="URLs das imagens a serem editadas. NB2 Edit suporta até 14 imagens."
    )
    num_images: int = Field(default=1, ge=1, le=4, description="Variações (1-4). Padrão: 1.")
    thinking_level: ThinkingLevel = Field(default=ThinkingLevel.HIGH, description="'high' preserva identidade.")
    safety_tolerance: SafetyTolerance = Field(default=SafetyTolerance.LEVEL_6, description="Padrão: '6'.")
    aspect_ratio: AspectRatio = Field(default=AspectRatio.STANDARD, description="Proporção. Padrão: '4:3'.")
    system_prompt: str = Field(default="", description="System prompt para estilo. Opcional.")
    enable_web_search: bool = Field(default=False, description="Busca na internet. +$0.015.")
    enhance_prompt: bool = Field(default=False, description="Prompt Enhancer. Default false para edição.")


TOOL_DEFINITION = {
    "name": "edit_image",
    "description": "Edita imagens com Nano Banana 2 Edit via Fal.ai. Suporta até 14 imagens. thinking='high' e safety='6' por padrão.",
    "parameters": {
        "type": "object",
        "properties": {
            "prompt": {"type": "string", "description": "Descrição da edição."},
            "image_urls": {"type": "array", "items": {"type": "string"}, "minItems": 1, "maxItems": 14},
            "num_images": {"type": "integer", "default": 1, "minimum": 1, "maximum": 4},
            "thinking_level": {"type": "string", "enum": ["minimal", "high"], "default": "high"},
            "safety_tolerance": {"type": "string", "enum": ["1","2","3","4","5","6"], "default": "6"},
            "aspect_ratio": {"type": "string", "enum": ["1:1","3:2","4:3","16:9","21:9","2:3","3:4","4:5","9:16","4:1","8:1","1:4","1:8","5:4"], "default": "4:3"},
            "system_prompt": {"type": "string"},
            "enable_web_search": {"type": "boolean", "default": False},
            "enhance_prompt": {"type": "boolean", "default": False}
        },
        "required": ["prompt", "image_urls"]
    },
    "_backend_config": {
        "motor": "nano-banana-2-edit",
        "resolution": "1K",
        "fal_model_endpoint": "fal-ai/nano-banana-2/edit",
        "cost_per_call_estimate": "$0.08"
    }
}
