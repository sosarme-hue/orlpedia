---
title: Inteligencia artificial en ORL
desc: La inteligencia artificial ya analiza imágenes del tímpano y de la laringe, ayuda a planificar la radioterapia, ajusta audífonos y puntúa estudios de sueño. Qué ha demostrado, qué está aprobado, sus riesgos y por qué no sustituye a la exploración.
img: noveda-inteligencia-artificial-en-
img_alt: Ilustración abstracta de una red neuronal superpuesta a un perfil de cabeza
img_pie: La inteligencia artificial aprende patrones a partir de miles de ejemplos, pero sus resultados deben validarse en pacientes reales.
health: si
grupo: Avances recientes
rel: novedades/audifonos-sin-receta-e-inteligencia-artificial, pruebas/otoscopia-y-otomicroscopia, pruebas/nasofibrolaringoscopia, tratamientos/radioterapia-en-cabeza-y-cuello, audiologia/audifonos-tipos-y-adaptacion
---
**En resumen**

- **Qué es:** Programas informáticos, sobre todo de **aprendizaje profundo** (redes neuronales), que aprenden a reconocer patrones en imágenes, sonidos o datos clínicos. En ORL se aplican a la otoscopia, la endoscopia laríngea, la imagen radiológica, la radioterapia, los audífonos, los implantes cocleares, el sueño y la voz; y los **grandes modelos de lenguaje** (tipo ChatGPT) se prueban para informar a pacientes y redactar documentos.
- **Qué ha demostrado:** En estudios con imágenes seleccionadas, los algoritmos clasifican fotos del tímpano o de la laringe con una precisión parecida a la de especialistas (en torno al 85-95 %, según el estudio). El contorneado automático de órganos para la radioterapia de cabeza y cuello ahorra tiempo y ya se usa en hospitales. Los audífonos con redes neuronales mejoran la comprensión en ruido.
- **Estado actual:** Hay herramientas comercializadas (contorneado para radioterapia, puntuación automática del sueño, procesado de sonido en audífonos), pero **muy pocas** para el diagnóstico ORL directo. En la Unión Europea, el **Reglamento de Inteligencia Artificial** (2024) considera de alto riesgo la IA de uso médico.
- **Qué falta por saber:** Si mejora los resultados de los pacientes (no solo la precisión en el laboratorio), cómo funciona fuera del centro que la desarrolló, cómo evitar sesgos y quién responde cuando se equivoca.

## Qué es la inteligencia artificial en medicina

La **inteligencia artificial (IA)** engloba técnicas que permiten a un ordenador realizar tareas que asociamos con la inteligencia humana. En medicina, la más útil hoy es el **aprendizaje automático**, y dentro de él el **aprendizaje profundo**: se muestra al programa miles de ejemplos ya etiquetados (por ejemplo, fotos de tímpanos con el diagnóstico correcto) y el sistema aprende, sin reglas explícitas, a reconocer el patrón. Después se prueba con imágenes nuevas.

Conviene distinguir tres conceptos que la prensa suele mezclar:

| Concepto | Qué significa | Ejemplo en ORL |
|---|---|---|
| **Precisión diagnóstica** | Aciertos del algoritmo frente a un patrón de referencia | Clasificar fotos de otoscopia como normales o con otitis |
| **Validación externa** | Si mantiene la precisión con datos de otros hospitales, otros equipos y otras poblaciones | Probar en otro país el modelo entrenado en un centro |
| **Beneficio clínico** | Si su uso cambia decisiones y mejora la salud de los pacientes | Menos antibióticos innecesarios, diagnóstico más precoz de un cáncer |

La mayoría de los estudios publicados se queda en el primer escalón. Muy pocos llegan al tercero.

## Aplicaciones en otorrinolaringología

### Oído y audición

- **Otoscopia asistida**: algoritmos entrenados con fotografías del tímpano distinguen tímpano normal, [otitis media aguda](../../enfermedades/otitis-media-aguda/), [otitis media con derrame](../../enfermedades/otitis-media-con-derrame/), perforación o tapón de cerumen. Una revisión sistemática con metaanálisis (Habib y colaboradores, *Clinical Otolaryngology*, 2022; 39 estudios) encontró precisiones altas (en torno al 91 % para distinguir tímpano normal de patológico en 14 estudios), pero casi siempre con imágenes de buena calidad y seleccionadas, y pocos estudios con validación externa. Su gran promesa está en lugares sin otorrinolaringólogo y en la telemedicina, combinada con otoscopios conectados al móvil. No sustituye la [otoscopia](../../pruebas/otoscopia-y-otomicroscopia/) hecha por un profesional que además ve al paciente.
- **Audiometría automatizada**: aplicaciones y audiómetros que adaptan los tonos según las respuestas, y pruebas de cribado como el test de dígitos en ruido o la aplicación hearWHO de la OMS. Sirven para **cribar**, no para diagnosticar: una [audiometría tonal liminar](../../pruebas/audiometria-tonal-liminar/) en cabina sigue siendo la referencia.
- **Audífonos**: los modelos recientes incorporan redes neuronales que separan la voz del ruido de fondo en tiempo real, clasifican el entorno acústico y ajustan los programas; algunos auriculares de consumo ya incluyen funciones de audífono autorizadas para la pérdida leve o moderada (ver [audífonos sin receta e inteligencia artificial](../audifonos-sin-receta-e-inteligencia-artificial/) y [tipos de audífonos y adaptación](../../audiologia/audifonos-tipos-y-adaptacion/)).
- **Implantes cocleares**: sistemas de programación asistida que proponen ajustes a partir de las mediciones y los resultados de cada paciente, y modelos que intentan predecir quién obtendrá más beneficio del [implante coclear](../../audiologia/implante-coclear-en-adultos/).
- **Vértigo**: análisis automático de los movimientos oculares grabados en vídeo (nistagmo, [vídeo-impulso cefálico](../../pruebas/video-head-impulse-test/)) para ayudar a distinguir causas periféricas y centrales. Es un campo prometedor pero aún de investigación; en urgencias, la exploración clínica con el [protocolo HINTS](../../pruebas/protocolo-hints/) sigue siendo clave.

### Nariz y senos

- Puntuación automática de la **TC de senos paranasales** (escala de Lund-Mackay, variantes anatómicas de riesgo antes de la cirugía) y reconocimiento de pólipos en la [endoscopia nasal](../../pruebas/endoscopia-nasal/).
- Ayuda a la **navegación quirúrgica** en la cirugía endoscópica nasosinusal, identificando estructuras en el vídeo.

### Laringe, voz y cáncer de cabeza y cuello

- **Endoscopia laríngea**: modelos que analizan imágenes de la [nasofibrolaringoscopia](../../pruebas/nasofibrolaringoscopia/) para distinguir lesiones benignas, premalignas y malignas. Un estudio chino (Xiong y colaboradores, *EBioMedicine*, 2019), con decenas de miles de imágenes, alcanzó una precisión en torno al 87 % para detectar el [cáncer de laringe](../../enfermedades/cancer-de-laringe/), similar a la de endoscopistas expertos.
- **Análisis de la voz**: la grabación de la voz como «biomarcador» para detectar disfonías orgánicas, cambios precoces de enfermedades neurológicas o la evolución tras la cirugía. Está en fase de investigación.
- **Imagen y anatomía patológica**: algoritmos que predicen en la TC la **extensión extraganglionar** de las metástasis cervicales (Kann y colaboradores, *Journal of Clinical Oncology*, 2020), con mejor rendimiento que los radiólogos en ese estudio, y que estiman el estado del VPH o el pronóstico a partir de las preparaciones histológicas digitalizadas.
- **Radioterapia**: el **contorneado automático** de los órganos de riesgo (glándulas salivales, médula, músculos de la deglución) es la aplicación más madura. El NICE la evaluó en 2023 y recomendó su uso mientras se recogen más datos, porque ahorra tiempo de los profesionales sin pérdida aparente de calidad, siempre con revisión humana (ver [radioterapia en cabeza y cuello](../../tratamientos/radioterapia-en-cabeza-y-cuello/)).

### Sueño

La **puntuación automática** de los estudios de sueño ([polisomnografía y poligrafía](../../pruebas/polisomnografia-y-poligrafia-respiratoria/)) mediante IA está autorizada en varios países y reduce el tiempo de análisis; también se investigan dispositivos domésticos y relojes que estiman el riesgo de apnea. Un resultado de un dispositivo de consumo no equivale a un diagnóstico.

### Grandes modelos de lenguaje

Los asistentes conversacionales se han probado para responder preguntas de examen de ORL, redactar informes, resumir historias y explicar enfermedades a pacientes. Los estudios (por ejemplo, Hoch y colaboradores, *European Archives of Oto-Rhino-Laryngology*, 2023) muestran resultados variables según la subespecialidad y la versión, con errores presentados con total seguridad («alucinaciones») y referencias bibliográficas inventadas. La OMS publicó en 2024 una guía específica sobre ética y gobernanza de estos modelos en salud.

**Importante**: un chatbot o una aplicación no puede mirarte el oído ni la garganta. Si tienes **pérdida brusca de audición en un oído**, **ronquera de más de tres semanas**, un **bulto en el cuello** que no desaparece o **vértigo con alteraciones neurológicas**, consulta con un profesional aunque una aplicación te tranquilice. Ante dificultad para respirar o vértigo con dificultad para hablar o debilidad, llama al **112**.

## Qué está aprobado y qué no

| Área | Ejemplos | Situación |
|---|---|---|
| **Audífonos y auriculares** | Reducción de ruido con redes neuronales; audífonos sin receta (FDA, 2022) | En uso; en Europa, como productos sanitarios con marcado CE |
| **Radioterapia** | Contorneado automático de órganos de riesgo | En uso en muchos hospitales, con revisión humana |
| **Sueño** | Puntuación automática de polisomnografías | Autorizada en varios países; en uso creciente |
| **Imagen radiológica** | Detección y medición en TC y RM | Muchas herramientas generales; pocas específicas de ORL |
| **Otoscopia y endoscopia** | Clasificación de imágenes del tímpano y la laringe | Sobre todo investigación; algunas herramientas comercializadas en pequeña escala |
| **Voz, vértigo, chatbots clínicos** | Biomarcadores vocales, análisis del nistagmo | Investigación |

La lista de productos sanitarios con IA autorizados por la FDA supera ya el millar, la mayoría en radiología; los de ORL son una pequeña parte. En la **Unión Europea**, el **Reglamento (UE) 2024/1689 de Inteligencia Artificial**, en vigor desde agosto de 2024, clasifica como de **alto riesgo** los sistemas de IA que son productos sanitarios, con obligaciones de transparencia, supervisión humana, calidad de los datos y gestión de riesgos que se aplicarán de forma escalonada hasta 2027, además del Reglamento de Productos Sanitarios. En **España**, la mayoría de estas herramientas se usa en hospitales concretos o en proyectos piloto.

## Riesgos y límites

- **Sesgo de los datos**: si un algoritmo se entrena con imágenes de un tipo de población, de un equipo o de un hospital, puede fallar con otras pieles, otros otoscopios u otras enfermedades.
- **Validación insuficiente**: muchos estudios usan imágenes «limpias» y seleccionadas; en la consulta real hay cerumen, movimiento, mala iluminación y enfermedades raras.
- **Cajas negras**: es difícil saber por qué el algoritmo decide algo, lo que complica detectar sus errores.
- **Sesgo de automatización**: el profesional tiende a fiarse del ordenador incluso cuando se equivoca.
- **Privacidad y protección de datos**: imágenes y grabaciones de voz son datos de salud sensibles.
- **Responsabilidad**: no está resuelto quién responde ante un error (el fabricante, el hospital o el clínico).
- **Desigualdad**: puede ampliar la brecha si solo llega a centros con recursos, o reducirla si se usa para llevar diagnóstico a zonas sin especialistas.

## Qué se hace en atención primaria

La IA puede convertirse en una aliada del médico de familia: fotografías del tímpano analizadas o enviadas por telemedicina, cribado auditivo automatizado en personas mayores (con su relación con la [audición y el deterioro cognitivo](../../audiologia/audicion-y-deterioro-cognitivo/)), apoyo a la decisión sobre antibióticos o priorización de derivaciones. Pero la responsabilidad clínica sigue siendo del profesional, y los criterios de derivación urgente o por sospecha de cáncer no cambian por lo que diga un programa.

## Qué falta por saber

- **Ensayos clínicos** que demuestren que el uso de la IA mejora la salud de los pacientes, reduce errores o hace el sistema más eficiente.
- Rendimiento en **poblaciones diversas** y en atención primaria, no solo en centros de referencia.
- Cómo integrarla en la historia clínica y en el trabajo diario sin añadir carga.
- Cómo formar a profesionales y pacientes para usarla con espíritu crítico.
- Marcos claros de **responsabilidad, financiación y evaluación continua** una vez comercializada.

## Fuentes

1. Habib AR, et al. Artificial intelligence to classify ear disease from otoscopy: a systematic review and meta-analysis. *Clin Otolaryngol*. 2022;47:401-413.
2. Xiong H, Lin P, Yu JG, et al. Computer-aided diagnosis of laryngeal cancer via deep learning based on laryngoscopic images. *EBioMedicine*. 2019;48:92-99.
3. Kann BH, Hicks DF, Payabvash S, et al. Multi-institutional validation of deep learning for pretreatment identification of extranodal extension in head and neck squamous cell carcinoma. *J Clin Oncol*. 2020;38:1304-1311.
4. National Institute for Health and Care Excellence (NICE). Artificial intelligence technologies to aid contouring for radiotherapy treatment planning: early value assessment (HTE11). 2023. nice.org.uk
5. Hoch CC, et al. ChatGPT's quiz skills in different otolaryngology subspecialties: an analysis of 2576 single-choice and multiple-choice board certification preparation questions. *Eur Arch Otorhinolaryngol*. 2023.
6. Organización Mundial de la Salud. *Ethics and governance of artificial intelligence for health: guidance on large multi-modal models*. Ginebra: OMS; 2024.
7. Reglamento (UE) 2024/1689 del Parlamento Europeo y del Consejo, de 13 de junio de 2024, por el que se establecen normas armonizadas en materia de inteligencia artificial. *Diario Oficial de la Unión Europea*, 12 de julio de 2024.
8. U.S. Food and Drug Administration (FDA). Artificial Intelligence-Enabled Medical Devices (listado actualizado). fda.gov
9. U.S. Food and Drug Administration (FDA). Medical devices; ear, nose, and throat devices; establishing over-the-counter hearing aids. Norma final, agosto de 2022.
10. Organización Mundial de la Salud. *World report on hearing*. Ginebra: OMS; 2021.
