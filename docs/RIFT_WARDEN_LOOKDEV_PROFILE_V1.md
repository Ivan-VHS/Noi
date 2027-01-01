# Rift Warden — Noi look-development profile v1

**Status:** look-development reference. The values below are an authoring profile; they are not yet an imported Noi LUT asset or an in-game grading file.

## Global grade

| Role | Color | Use |
|---|---|---|
| deep umber | `#3E2723` | old wood, leather, warm shadow |
| raw sienna | `#5D4037` | stone/wood midtones |
| iron charcoal | `#212121` | deepest neutral structure |
| bone parchment | `#EFEBE9` | readable text, highlights |
| forge amber | `#FFB300` | practical lights, seals, successful strike |
| rift violet | `#6A1B9A` | Echo phase and rift emission |
| verdigris | `#558B2F` | swamp growth and damp stone |
| blood rust | `#B71C1C` | telegraph and hull danger |
| spectral cyan | `#00838F` | very restrained steel/moon accents |

Use a 60/30/10 balance: 60% earth/charcoal, 30% material mids, 10% accents. Keep global saturation restrained; allow amber/violet/crimson to peak only at gameplay focal points.

## Three mask looks

**Hogfather / first two seals**
- Warm key: 2700–3500 K lantern/forge practicals.
- Cool fill: moonlit snow/ash, desaturated blue.
- Materials: aged hide, scratched butcher iron, worn leather and snow-damp stone.
- Contrast: strong silhouette; keep eyes, tusks and cleaver readable.

**Swamp Golem / middle two seals**
- Key: cold moonlight; local bioluminescent purple and fungus-green emitters.
- Materials: porous stone, moss in cracks, wet roots and dark water.
- Contrast: fog layers reduce distant detail; eyes stay the brightest focal point.

**Clockwork Executioner / final two seals**
- Key: amber furnace visible through the chest.
- Fill: spectral blue/steel rain and wet masonry reflections.
- Materials: oxidized copper, dark iron, polished contact edges and repair seams.
- Contrast: geometric silhouette and blade edge remain readable against rain.

## Review checklist

1. Compare the warm/cool split on calibrated SDR and wide-gamut displays.
2. Check black detail: charcoal shadows must not clip to solid black.
3. Verify text and telegraph contrast independently of color perception.
4. Keep bloom local to emissive materials; no global haze over HUD data.
5. Maintain a neutral reference export beside each creative LUT.
6. Record source clip, LUT hash, color space, display transform and export settings for every approved look.

No existing Noi LUT, lens profile or source media is being silently overwritten by this brief.
