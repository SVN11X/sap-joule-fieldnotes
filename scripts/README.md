> [English version](README.en.md)

# scripts

Automatización de compilación y revisión UX para este repositorio.

## Qué va aquí

- `render_all.py`: Valida puntuación en `content/01-*.json` hasta `content/10-*.json`, compila cada presentación en `decks/*.pptx` usando el repositorio hermano `sap_pptx_template` (`SAP_PPTX_TEMPLATE_DIR`), aplica el acabado estructural de SAP Joule Studio, incrusta ilustraciones locales para el Módulo 09, verifica que ningún `.pptx` supere 5 MB y ejecuta `ux_lint.py` sobre cada archivo generado.
- `style_sap_joule.py`: Pasada posterior al renderizado que añade el borde lateral Deep Cobalt / Joule Indigo, el lienzo Horizon Mist y divisores de cabecera y pie manteniendo `ux_lint.py` en cero errores. También reemplaza marcadores con las figuras locales de `figures/` (`replace_local_figures`) y escribe `visual.pie` bajo la imagen de cada lámina `concepto_visual`.

## Uso

```powershell
python scripts/render_all.py
```
