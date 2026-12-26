# Galería ilustrada: las pantallas del examen, paso a paso

Doce ilustraciones para recorrer con la vista el simulacro de `content/08-simulacro-examen-practico.md`. Las creó el autor de este repositorio con Gemini, una IA que genera imágenes. **No son capturas de Joule Studio.** Los menús y los números son inventados.

Úsalas para entender el orden y qué explicar en cada paso. No las muestres en el examen: ahí el avatar pide ver tu propio agente. Cada lámina dice dónde está esa información en el producto real.

Esta es la **versión B** de la práctica. La **versión A** es el simulacro escrito, con otro caso y con pronunciación. Al terminar cada lámina, responde la pregunta equivalente:

| Láminas | Preguntas del simulacro |
| :--- | :--- |
| 1 a 3 | 1, 2 y 3 |
| 4 | 5 |
| 5 y 6 | 6 y 7 |
| 7 | 8 |
| 8 y 9 | 9 y 10 |
| 10 | 11 |
| 11 | 12 |
| 12 | 13 |

## Tu agente: revisión de facturación

### 1. El prompt del agente

![El prompt del agente. Ilustración generada con IA, no es una captura.](../figures/agent-01-develop-prompt.jpg)

- **Qué aprender:** El prompt fija las dos herramientas de lectura, cuándo usar cada una y lo que el agente no puede hacer.
- **En el Joule Studio real:** El prompt se ve en **Solution Artifacts**, tu agente, **System Prompt**.

### 2. El resumen de la intención

![El resumen de la intención. Ilustración generada con IA, no es una captura.](../figures/agent-02-intent-summary.jpg)

- **Qué aprender:** Primero el problema, luego las metas de negocio y al final cómo se mide el éxito.
- **En el Joule Studio real:** Está en **Solution Progress**, **Intent Summary**, como un documento `Intent.md`.

### 3. Los límites del agente

![Los límites del agente. Ilustración generada con IA, no es una captura.](../figures/agent-03-guardrails.jpg)

- **Qué aprender:** La lista separa lo prohibido de la conducta segura cuando llega un pedido fuera de alcance.
- **En el Joule Studio real:** Los límites están dentro de **Requirements**, con códigos como G1 y G2.

### 4. El resumen de pruebas

![El resumen de pruebas. Ilustración generada con IA, no es una captura.](../figures/agent-04-testing-overview.jpg)

- **Qué aprender:** Lee cinco datos: total, aprobadas, fallidas, puntaje y cobertura.
- **En el Joule Studio real:** Los números salen de tus propias pruebas. El video muestra 208 pruebas y 87,54 % de cobertura.

### 5. Una revisión completa

![Una revisión completa. Ilustración generada con IA, no es una captura.](../figures/agent-05-preview-review.jpg)

- **Qué aprender:** Cada diferencia muestra lo acordado, lo real y la brecha: 47 menos 30 son 17 días, y 112.000 menos 100.000 son 12.000 EUR.
- **En el Joule Studio real:** El chat se llama **Preview with Mock Data**.

### 6. Un pedido rechazado

![Un pedido rechazado. Ilustración generada con IA, no es una captura.](../figures/agent-06-preview-refusal.jpg)

- **Qué aprender:** El agente rechaza el crédito, explica por qué y ofrece una revisión.
- **En el Joule Studio real:** La respuesta real cambia cada vez. Lee la que salga en tu pantalla.

### 7. Los registros

![Los registros. Ilustración generada con IA, no es una captura.](../figures/agent-07-logs.jpg)

- **Qué aprender:** `INFO` es actividad normal, `WARN` pide atención y `ERROR` indica un paso fallido.
- **En el Joule Studio real:** Los registros están en **Console**, pestaña **Logs**, y los hitos se ven como `agent:M1.achieved`.

## Tu extensión: cierre financiero

### 8. La extensión

![La extensión. Ilustración generada con IA, no es una captura.](../figures/extension-01-overview.jpg)

- **Qué aprender:** La extensión se apoya en el agente de SAP y agrega solo lo propio de la empresa.
- **En el Joule Studio real:** Las extensiones disponibles hoy son de tipo **Instructions**. No agregan capacidades nuevas.

### 9. Lo que pediste y lo que agregó Joule

![Lo que pediste y lo que agregó Joule. Ilustración generada con IA, no es una captura.](../figures/extension-02-intent-summary.jpg)

- **Qué aprender:** Compara el pedido original, a la derecha, con el resumen generado.
- **En el Joule Studio real:** El pedido aparece en el panel derecho del chat, no en un cuadro *Original Prompt*.

### 10. Las tres reglas en orden

![Las tres reglas en orden. Ilustración generada con IA, no es una captura.](../figures/extension-03-escalation-rules.jpg)

- **Qué aprender:** Si un documento cumple dos reglas, manda la de mayor prioridad y se muestran ambas.
- **En el Joule Studio real:** Tu enunciado define las reglas y los montos. Usa los tuyos.

### 11. El límite de solo lectura

![El límite de solo lectura. Ilustración generada con IA, no es una captura.](../figures/extension-04-read-only.jpg)

- **Qué aprender:** La extensión no contabiliza, no cambia y no aprueba nada.
- **En el Joule Studio real:** El límite está en **Requirements** y en la **Instruction** de la extensión.

### 12. Los escenarios de prueba

![Los escenarios de prueba. Ilustración generada con IA, no es una captura.](../figures/extension-05-test-scenarios.jpg)

- **Qué aprender:** Un caso por regla y uno para el límite de solo lectura.
- **En el Joule Studio real:** Aquí figuran como *Passed*. Sin desplegar la extensión son un plan, no un resultado.

## Fuentes

- Artani, S. (2026, 4 de diciembre). *How I Passed SAP Joule Studio Certification | Exam Experience, Questions & Preparation* [Video]. YouTube. https://www.youtube.com/watch?v=KjxwsiBVF5M
- SAP SE. (n.d.). *Agent Extensions*. SAP Help Portal. https://help.sap.com/docs/joule-studio/joule-studio/agent-extensions
