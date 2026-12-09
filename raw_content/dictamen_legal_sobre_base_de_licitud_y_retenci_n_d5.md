# Dictamen Legal – Evaluación de Privacidad y Bases de Licitud (Requerimiento D5)

* **De:** Área Legal y Protección de Datos Personales
* **Para:** Equipo de Producto e Ingeniería
* **Asunto:** Validación de base legal, naturaleza jurídica y retención de datos técnicos capturados en el inicio de sesión (*Login*).
* **Marco Normativo Aplicable:** Ley N.° 29733 (Ley de Protección de Datos Personales del Perú) y su Reglamento (D.S. N.° 003-2013-JUS), en alineación con los estándares del Reglamento General de Protección de Datos (RGPD - UE 2016/679).
* **Fecha:** 6 de diciembre de 2026
* **Estado:** Aprobado con condiciones de retención y transparencia.

---

## 1. Calificación Jurídica: ¿Son datos personales la IP y el ID de equipo?

**Sí.** Tanto bajo el criterio de la Autoridad Nacional de Protección de Datos Personales (ANPD) en Perú como bajo la jurisprudencia del Tribunal de Justicia de la Unión Europea (RGPD Art. 4.1), la **dirección IP** y el **identificador único del dispositivo** (IMEI, Android ID, IDFV o UUID persistente) califican como **datos personales**. 

Al vincularse directamente con una cuenta de usuario autenticada en el momento del *login*, permiten identificar de forma directa o indirecta a una persona natural (el operador, transportista o administrador), por lo que están sujetos a las obligaciones de licitud, proporcionalidad, información y seguridad.

---

## 2. Determinación de la Base Legal por Categoría de Dato

Se valida la captura de los seis parámetros solicitados en D5 sin necesidad de recabar un consentimiento expreso adicional (*opt-in* separado), siempre que el tratamiento se limite estrictamente a fines operativos, de soporte técnico, diagnóstico de conectividad y seguridad de la cuenta:

| Dato Capturado en Login | Naturaleza | Base Legal Aplicable (Perú / RGPD) | Justificación Jurídica |
| :--- | :--- | :--- | :--- |
| **Versión de SDK** | Dato técnico no personal (aislado) | **Ejecución de relación contractual** (Art. 14.5 Ley 29733 / Art. 6.1.b RGPD) | Necesario para garantizar la compatibilidad operativa de la app y la correcta transmisión de telemetría. |
| **Sistema Operativo (SO)** | Dato técnico no personal (aislado) | **Ejecución de relación contractual** (Art. 14.5 Ley 29733 / Art. 6.1.b RGPD) | Indispensable para aplicar políticas de gestión de batería y permisos de ubicación en segundo plano según versión. |
| **Marca y Modelo** | Dato técnico no personal (aislado) | **Interés legítimo** (Art. 6.1.f RGPD) / **Ejecución contractual** | Permite diagnosticar fallos de hardware o restricciones de fabricantes en zonas de baja cobertura celular. |
| **Dirección IP** | **Dato Personal** | **Interés legítimo** (Art. 6.1.f RGPD) y **Seguridad de la información** (Art. 14.9 Ley 29733) | Necesaria para prevención de fraude, detección de accesos no autorizados, auditoría de sesiones y diagnóstico de red móvil. |
| **Identificador de Equipo** | **Dato Personal** | **Ejecución de relación contractual** e **Interés legítimo** | Vincula la sesión activa a un terminal autorizado, evita suplantación de identidad y permite auditar pérdidas de reporte GPS. |

> **Nota sobre Identificadores:** Se instruye al equipo técnico priorizar identificadores reseteables o a nivel de aplicación (como `App Set ID` en Android o `IDFV` en iOS) frente a identificadores de hardware inmutables (IMEI), en cumplimiento del principio de minimización de datos.

---

## 3. Validación de Actualización en Login y Plazos de Retención

1. **Actualización en cada inicio de sesión:** **Es jurídicamente aceptable y recomendada**, ya que cumple con el **principio de calidad y veracidad** (Art. 8 de la Ley N.° 29733 / Art. 5.1.d del RGPD), asegurando que el registro del dispositivo activo se mantenga exacto y actualizado ante cambios de terminal o actualizaciones de sistema operativo del usuario.
2. **Definición obligatoria de retención (Subsanación a D5):** Dado que el documento D5 omite el plazo de conservación, el área legal establece los siguientes límites vinculantes que deben incorporarse a la especificación técnica:
   * **Registro activo de sesión:** Se conserva mientras la cuenta del usuario permanezca activa y por un máximo de **90 días calendario** posteriores a la última sesión para fines de soporte técnico y resolución de incidencias en ruta.
   * **Logs de auditoría y seguridad (IP / ID de equipo):** Se conservarán por un plazo máximo de **12 meses** desde su captura para atender eventuales requerimientos de auditoría, investigación de siniestros o incidentes de seguridad, procediendo luego a su **anonimización irreversible o supresión segura**.

---

## 4. Condición de Cierre (Deber de Información)

Para dar por cerrado este punto en producción, la Política de Privacidad y el aviso informativo accesible desde la pantalla de inicio de sesión deben detallar explícitamente que al iniciar sesión se recopilan estos datos técnicos (incluyendo IP e identificador de dispositivo) con fines de seguridad, soporte operativo y diagnóstico de conectividad.