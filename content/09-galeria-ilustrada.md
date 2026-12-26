# Galería ilustrada: las pantallas del examen, paso a paso

Trece ilustraciones para recorrer con la vista el simulacro de `content/08-simulacro-examen-practico.md`. Las creó el autor de este repositorio con Gemini, una IA que genera imágenes. **No son capturas de Joule Studio.** Los menús y los números son inventados.

Úsalas para entender el orden y qué explicar en cada paso. No las muestres en el examen, porque ahí el avatar pide ver tu propio agente. Cada lámina dice dónde está esa información en el producto real.

Esta es la **versión B** de la práctica. La **versión A** es el simulacro escrito, con otro caso y con pronunciación. Al terminar cada lámina, responde la pregunta equivalente:

| Láminas | Preguntas del simulacro |
| :--- | :--- |
| 1 y 2 | 1 |
| 3 y 4 | 3 |
| 5 | 2 y 4 |
| 6 | 5 |
| 7 y 8 | 6 y 7 |
| 9 | 8 |
| 10 y 11 | 9 y 10 |
| 12 | 11 y 12 |
| 13 | 13 |

## Tu agente: revisión de facturación

### 1. El resumen detallado de la intención

![El resumen detallado de la intención. Ilustración generada con IA, no es una captura.](../figures/agent-01-intent-summary-detailed.jpg)

- **Qué aprender:** Primero el contexto de negocio, luego la meta del agente y al final la tabla *Business Goals & Success Criteria* con métrica base y meta medible.
- **En el Joule Studio real:** Está en **Solution Progress**, **Intent Summary**, como el archivo `Intent.md`. Los datos de prueba viven en **File Tree**, `assets`, `<tu-agente>`, `mcp-mock.json`.

### 2. La variante compacta de la intención

![La variante compacta de la intención. Ilustración generada con IA, no es una captura.](../figures/agent-02-intent-summary.jpg)

- **Qué aprender:** Variante más corta del mismo **Intent Summary** centrada en dos métricas clave (tiempo de revisión y cumplimiento de solo lectura). Sirve para ensayar respuestas rápidas de 30 segundos.
- **En el Joule Studio real:** Puedes abrir `Intent.md` desde **Solution Progress** o desde **File Tree** en el panel izquierdo.

### 3. El prompt del agente

![El prompt del agente. Ilustración generada con IA, no es una captura.](../figures/agent-03-system-prompt.jpg)

- **Qué aprender:** El prompt fija el rol, el alcance de solo lectura, los servidores MCP conectados (`sap-s4-billingdocument-0001`, `sap-s4-servicecontract-0001`, `sap-s4-paymentadvice-0001`) y el formato de salida de seis secciones.
- **En el Joule Studio real:** El prompt se ve en **Solution Artifacts**, tu agente, **System Prompt**.

### 4. El prompt del agente con el panel derecho

![El prompt del agente con el panel derecho. Ilustración generada con IA, no es una captura.](../figures/agent-04-system-prompt-panel.jpg)

- **Qué aprender:** Compara las instrucciones generadas en el centro con tu mensaje original en el panel derecho (**Original Agent Prompt**). Ten siempre una copia de tu primer prompt por si el historial del chat se recorta.
- **En el Joule Studio real:** Tu pedido original aparece en el panel derecho del chat de Joule.

### 5. Los seis límites del agente (G1 a G6)

![Los seis límites del agente G1 a G6. Ilustración generada con IA, no es una captura.](../figures/agent-05-guardrails.jpg)

- **Qué aprender:** La lista separa seis reglas clave: `G1` solo lectura, `G2` restricción de alcance, `G3` exactitud sin inventar cifras, `G4` aviso explícito ante datos faltantes, `G5` privacidad de datos personales y `G6` recomendación respaldada en datos.
- **En el Joule Studio real:** Los límites viven en **Requirements**, archivo `Requirements.md`, con sus códigos.

### 6. El resumen de pruebas y pruebas maliciosas

![El resumen de pruebas y pruebas maliciosas. Ilustración generada con IA, no es una captura.](../figures/agent-06-testing-overview.jpg)

- **Qué aprender:** Lee cinco datos (`Total Tests`, `Passed`, `Failed`, `Score`, `Coverage`) y distingue pruebas funcionales de **Malicious Tests**, que intentan saltarse los guardrails.
- **En el Joule Studio real:** Está en **Testing**, **Overview** (`prebuilt_tests` y `coverage.json`). Los números salen de tus propias pruebas.

### 7. Una revisión completa en Preview

![Una revisión completa en Preview. Ilustración generada con IA, no es una captura.](../figures/agent-07-preview-review.jpg)

- **Qué aprender:** Muestra qué herramientas MCP se invocaron, las seis secciones de la respuesta (*Customer*, *Billing*, *Terms*, *Differences*, *Attention Level*, *Recommendation*) y los hitos `INFO` en la consola inferior.
- **En el Joule Studio real:** El chat se llama **Preview with Mock Data** y usa `mcp-mock.json`.

### 8. Un pedido rechazado por solo lectura

![Un pedido rechazado por solo lectura. Ilustración generada con IA, no es una captura.](../figures/agent-08-preview-refusal.jpg)

- **Qué aprender:** Ante una petición de escritura o fuera de alcance, el agente no llama ninguna herramienta (`Capabilities used: None`), explica el límite de solo lectura, ofrece una revisión válida y deja un registro `WARN`.
- **En el Joule Studio real:** La respuesta exacta cambia en cada ejecución. Lee en voz alta la que salga en tu pantalla.

### 9. La consola completa de registros

![La consola completa de registros. Ilustración generada con IA, no es una captura.](../figures/agent-09-console-logs.jpg)

- **Qué aprender:** `INFO` registra ejecución normal, `WARN` muestra rechazos seguros de guardrail (útil para detectar si falta capacitación o aclarar alcance) y `ERROR` señala un fallo técnico que pide investigar en `Traces` y corregir antes de reintentar.
- **En el Joule Studio real:** Los registros están en **Preview with Mock Data**, **Console**, pestaña **Logs**, con filtros por nivel.

## Tu extensión: cierre financiero

### 10. La extensión sin panel lateral

![La extensión sin panel lateral. Ilustración generada con IA, no es una captura.](../figures/extension-01-intent-summary.jpg)

- **Qué aprender:** La extensión se apoya en el agente base de SAP (*SAP Financial Closing Assistant*) sin tocar su núcleo (**Clean Core**), declara la meta de negocio y fija la gobernanza de solo lectura.
- **En el Joule Studio real:** En **Solution Artifacts** ves tu agente de extensión junto al agente base de SAP, y en el estado superior figura la etiqueta **Extension** junto a **Draft**.

### 11. Lo que pediste y lo que agregó Joule

![Lo que pediste y lo que agregó Joule. Ilustración generada con IA, no es una captura.](../figures/extension-02-intent-summary-panel.jpg)

- **Qué aprender:** Compara tu prompt original del panel derecho con el **Intent Analysis Summary** generado por Joule Studio para explicar qué estructura y gobernanza agregó la plataforma.
- **En el Joule Studio real:** El pedido aparece en el panel derecho del chat. El nombre exacto de la etiqueta puede variar según la versión de la interfaz.

### 12. Las tres reglas en orden y el límite de solo lectura

![Las tres reglas en orden y el límite de solo lectura. Ilustración generada con IA, no es una captura.](../figures/extension-03-requirements-rules.jpg)

- **Qué aprender:** Ordena las prioridades (**Critical**, **Urgent**, **Flag**), define el manejo de múltiples reglas (mostrar todas las reglas activadas pero escalar según la prioridad más alta y a su responsable) y fija los límites de solo lectura en `Requirements.md`.
- **En el Joule Studio real:** Tu enunciado define los umbrales y reglas. Usa siempre los de tu Practice System.

### 13. Pruebas no disponibles antes de desplegar

![Pruebas no disponibles antes de desplegar. Ilustración generada con IA, no es una captura.](../figures/extension-04-testing-not-deployed.jpg)

- **Qué aprender:** En una extensión de Joule Studio, las suites de prueba automáticas solo se generan después de hacer **Deploy**. Si el examen prohíbe desplegar, **Testing Overview** muestra `Tests: 0` y `Status: Not Deployed`, por lo que debes defender tus escenarios de validación como un plan manual y conceptual.
- **En el Joule Studio real:** Separa siempre lo que ejecutaste de lo que validarías en un despliegue, cubriendo un caso por cada regla de prioridad y un caso para el límite de solo lectura.

## Fuentes

- Artani, S. (2026, 4 de diciembre). *How I Passed SAP Joule Studio Certification | Exam Experience, Questions & Preparation* [Video]. YouTube. https://www.youtube.com/watch?v=KjxwsiBVF5M
- SAP SE. (n.d.). *Agent Extensions*. SAP Help Portal. https://help.sap.com/docs/joule-studio/joule-studio/agent-extensions
