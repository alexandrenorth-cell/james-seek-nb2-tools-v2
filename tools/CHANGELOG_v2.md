# CHANGELOG — James Seek 2.0 (NB2 Optimization)

**Data:** 8 de Maio de 2026  
**Versão:** 2.0.0  
**Escopo:** Otimização total das tools de imagem com base na doc Fal.ai e diretrizes do Chefe.

---

## 🎯 Objetivo

Foco 100% em **Nano Banana 2 (NB2)**, removendo GPT Image 2, e adicionando parâmetros críticos.

---

## ✅ ADICIONADO

| Parâmetro | Tipo | Default | Descrição |
|-----------|------|---------|-----------|
| `num_images` | int (1-4) | 4 | Múltiplas variações em 1 chamada |
| `thinking_level` | enum | `"high"` | 🚨 Preserva identidade de pessoas/animais |
| `safety_tolerance` | enum | `"6"` | Controle de bloqueios — 6 = menos restritivo |
| `system_prompt` | string | `""` | Guia de estilo global |
| `enable_web_search` | boolean | `false` | Referências reais (+$0.015) |

---

## ❌ REMOVIDO

| Item | Motivo |
|------|--------|
| `quality` (standard/premium) | Só NB2 |
| `resolution` exposto | 🔒 Fixo 1K |
| GPT Image 2 | NB2 resolve 95%+ |
| 2K/4K automático | Só via `upscale_image` |

---

## 🔒 CONFIGURAÇÃO PADRÃO

```json
{
  "generate_image": {
    "motor": "nano-banana-2",
    "num_images": 4,
    "thinking_level": "high",
    "safety_tolerance": "6",
    "resolution": "1K",
    "enhance_prompt": true,
    "enhance_intensity": "balanced"
  },
  "edit_image": {
    "motor": "nano-banana-2-edit",
    "num_images": 1,
    "thinking_level": "high",
    "safety_tolerance": "6",
    "resolution": "1K"
  }
}
```

---

## 💰 CUSTOS

| Operação | Antes | Depois |
|----------|-------|--------|
| 4 imagens | 4 chamadas (~$0.32) | 1 chamada (~$0.32) |
| thinking=high | — | $0 (incluso) |
| web_search | — | +$0.015 |

---

## ⚠️ REGRAS

1. **NUNCA usar 2K/4K** — upscale só sob demanda
2. **thinking_level="high" OBRIGATÓRIO** para pessoas/animais
3. **safety_tolerance="6"** evita falsos bloqueios
4. **num_images=4 padrão** na geração
