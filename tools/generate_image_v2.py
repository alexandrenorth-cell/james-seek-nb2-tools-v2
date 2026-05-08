"""
generate_image_v2.py — Ferramenta de Geração de Imagens (NB2 Exclusivo)
James Seek 2.0 — Maio 2026

ATUALIZAÇÃO: Foco 100% em Nano Banana 2. GPT Image 2 removido.
Parâmetros novos: num_images, thinking_level, safety_tolerance, system_prompt, enable_web_search.
Resolução fixa em 1K. Upscale apenas sob demanda do Chefe.
"""

from pydantic import BaseModel, Field
from typing import Optional, Literal
from enum import Enum


# ─── Tipos e Enums ─────────────────────────────────────────────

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
    LEVEL_1 = "1"   # Mais restritivo
    LEVEL_2 = "2"
    LEVEL_3 = "3"
    LEVEL_4 = "4"   # Default do Fal.ai
    LEVEL_5 = "5"
    LEVEL_6 = "6"   # Menos restritivo = recomendado


# ─── Schema de Parâmetros ────────────────────────────────────

class GenerateImageParams(BaseModel):
    """
    Geração de imagens com Nano Banana 2 (NB2).
    Configuração padrão otimizada: 4 imagens, 1K, thinking high, safety 6.
    """
    prompt: str = Field(
        ...,
        description="Descrição da imagem a ser gerada. Seja descritivo. Ex: 'moto de enduro vermelha em trilha de montanha ao pôr do sol, com poeira suspensa e luz dourada'"
    )

    num_images: int = Field(
        default=4,
        ge=1,
        le=4,
        description="Número de variações a gerar (1-4). Padrão: 4."
    )

    thinking_level: ThinkingLevel = Field(
        default=ThinkingLevel.HIGH,
        description="Nível de raciocínio do modelo. 'high' é ESSENCIAL para preservar identidade de pessoas/animais e detalhes finos. 'minimal' para geração rápida (sacrifica precisão). Padrão: 'high'."
    )

    safety_tolerance: SafetyTolerance = Field(
        default=SafetyTolerance.LEVEL_6,
        description="Nível de tolerância do filtro de segurança. '6' = menos bloqueios (recomendado). '1' = mais restritivo. Padrão: '6'."
    )

    aspect_ratio: AspectRatio = Field(
        default=AspectRatio.STANDARD,
        description="Proporção da imagem. Padrão: '4:3'."
    )

    system_prompt: str = Field(
        default="",
        description="System prompt para guiar o estilo de TODAS as gerações. Ex: 'Fotografia profissional, iluminação natural, estilo editorial'. Opcional."
    )

    enable_web_search: bool = Field(
        default=False,
        description="Permite que o modelo pesquise referências reais na internet. Útil para locais/pessoas reais. Custa +$0.015 por chamada. Padrão: false."
    )

    enhance_prompt: bool = Field(
        default=True,
        description="Ativar o Prompt Enhancer (adiciona direção de iluminação, composição e estilo automaticamente). Default: true."
    )

    enhance_intensity: Literal["light", "balanced", "heavy"] = Field(
        default="balanced",
        description="Intensidade do Prompt Enhancer. 'light' (1 frase), 'balanced' (padrão), 'heavy' (máximo detalhe)."
    )

    seed: Optional[int] = Field(
        default=None,
        description="Seed para reprodutibilidade (opcional). Mesmo prompt + seed = mesma imagem."
    )


# ─── Tool Definition ─────────────────────────────────────────

TOOL_DEFINITION = {
    "name": "generate_image",
    "description": "Gera imagens profissionais usando Nano Banana 2 (NB2) via Fal.ai. Por padrão, gera 4 variações em 1K com thinking='high' e safety='6'. Não use 2K/4K — upscale sob demanda.",

    "parameters": {
        "type": "object",
        "properties": {
            "prompt": {
                "type": "string",
                "description": "Descrição da imagem a ser gerada. Ex: 'moto de enduro vermelha em trilha de montanha ao pôr do sol'"
            },
            "num_images": {
                "type": "integer",
                "default": 4,
                "minimum": 1,
                "maximum": 4,
                "description": "Número de variações (1-4). Padrão: 4."
            },
            "thinking_level": {
                "type": "string",
                "enum": ["minimal", "high"],
                "default": "high",
                "description": "Nível de raciocínio: 'high' para preservar identidade/detalhes, 'minimal' para velocidade."
            },
            "safety_tolerance": {
                "type": "string",
                "enum": ["1", "2", "3", "4", "5", "6"],
                "default": "6",
                "description": "Tolerância do filtro de segurança. '6' = menos bloqueios."
            },
            "aspect_ratio": {
                "type": "string",
                "enum": ["1:1", "3:2", "4:3", "16:9", "21:9", "2:3", "3:4", "4:5", "9:16", "4:1", "8:1", "1:4", "1:8", "5:4"],
                "default": "4:3",
                "description": "Proporção da imagem."
            },
            "system_prompt": {
                "type": "string",
                "description": "System prompt para guiar estilo de todas as gerações. Opcional."
            },
            "enable_web_search": {
                "type": "boolean",
                "default": False,
                "description": "Permite busca na internet para referências reais. +$0.015."
            },
            "enhance_prompt": {
                "type": "boolean",
                "default": True,
                "description": "Ativar Prompt Enhancer automático."
            },
            "enhance_intensity": {
                "type": "string",
                "enum": ["light", "balanced", "heavy"],
                "default": "balanced",
                "description": "Intensidade do Prompt Enhancer."
            },
            "seed": {
                "type": "integer",
                "description": "Seed para reprodutibilidade (opcional)."
            }
        },
        "required": ["prompt"]
    },

    "_backend_config": {
        "motor": "nano-banana-2",
        "resolution": "1K",
        "fal_model_endpoint": "fal-ai/nano-banana-2",
        "cost_per_call_estimate": "$0.32"
    }
}
