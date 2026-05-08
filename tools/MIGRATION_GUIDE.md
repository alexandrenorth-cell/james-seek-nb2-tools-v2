# GUIA DE MIGRAÇÃO — Tools v1 → v2

**Para:** Time de Backend / DevOps  
**De:** James Seek (via Alexandre Martins)  
**Data:** 8 de Maio de 2026  
**Tempo estimado:** 5-10 minutos

---

## 📋 CHECKLIST

### Passo 1: Substituir Definições
- [ ] Substituir `generate_image` por `tools/generate_image_v2.py`
- [ ] Substituir `edit_image` por `tools/edit_image_v2.py`

### Passo 2: Atualizar Handlers
- [ ] Remover fallback ao GPT Image 2
- [ ] Hardcodar `resolution = "1K"` (não expor ao agente)
- [ ] Mapear novos parâmetros para API Fal.ai:
  - `num_images` → `num_images`
  - `thinking_level` → `thinking_level`
  - `safety_tolerance` → `safety_tolerance`
  - `system_prompt` → `system_prompt`
  - `enable_web_search` → `enable_web_search`

### Passo 3: Atualizar System Prompt do Agente
- [ ] Remover: "GPT Image 2", "quality premium", "2K", "4K"
- [ ] Adicionar: "SEMPRE NB2. 1K fixo. Upscale sob demanda."
- [ ] Trocar "4 chamadas paralelas" por "use num_images=4"

### Passo 4: Validar
- [ ] Testar `generate_image` → 4 imagens 1K
- [ ] Testar `edit_image` com imagem de referência
- [ ] Verificar custo (~$0.32/lote de 4)
- [ ] Confirmar `thinking_level="high"` no request

### Passo 5: Rollback (se necessário)
- [ ] Manter backup das definições antigas
- [ ] Reverter em caso de falha

---

## 🔧 ENDPOINTS FAL.AI

| Tool | Endpoint |
|------|----------|
| `generate_image` | `https://api.fal.ai/v1/fal-ai/nano-banana-2` |
| `edit_image` | `https://api.fal.ai/v1/fal-ai/nano-banana-2/edit` |
| `upscale_image` | `https://api.fal.ai/v1/fal-ai/seedvr2` (não alterar) |

---

## 📞 DÚVIDAS?

Falar com **Alexandre Martins** (CEO) — ele tem o contexto completo.

**Fim do guia.**
