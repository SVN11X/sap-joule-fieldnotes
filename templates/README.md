> [English version](README.en.md)

# templates

Referencia del sistema de diseño para compilar `content/*.json` en presentaciones PowerPoint (`.pptx`).

## Sistema de diseño

Las diez presentaciones se compilan con el repositorio externo **SAP Horizon Executive 2026** (`sap_pptx_template`):

- **Ruta local hermana:** `../sap_pptx_template` (configurable con `SAP_PPTX_TEMPLATE_DIR`)
- **Maestros de diapositiva:** `M01_Cover_Dark` a `M12_Decision_Closure`
- **Tipografía:** SAP `72 Brand` (títulos), `72` (cuerpo) y `72 Mono` (código y logs)
- **Modo de aprendizaje:** `aprendizaje_sap` con cuestionarios revelados al clic y pasos progresivos
- **Validación UX:** `scripts/ux_lint.py` exigido en cero errores y cero advertencias

Mantén `sap_pptx_template` sin modificar y no copies sus binarios en esta carpeta.
