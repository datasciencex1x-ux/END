# ÑEQUE — Plataforma Digital de Actividad Física para Chile
## Documento Maestro de Diseño Estratégico (v1.0)

> **Equipo autor:** Chief Product Officer · Lead UX/UI Designer · Behavioral Scientist
> **Fundamento empírico:** Encuesta Nacional de Calidad de Vida y Salud (ENCAVI), base de microdatos analizada (n = 16.590 personas de 15+ años, estimaciones ponderadas con factor de expansión poblacional `w_personas_cal`).
> **Estándar de referencia:** Apple Fitness+, Strava, Peloton — adaptado a la realidad sociodemográfica chilena.

---

**"Ñeque"** — chilenismo para *fuerza, energía, empuje*. El nombre de trabajo de la plataforma condensa la tesis del producto: la energía ya existe en las personas; el diseño debe eliminar lo que la bloquea.

---

## 1. Análisis UX Basado en Datos (ENCAVI Insights)

### 1.1 La evidencia: qué dice la ENCAVI

Todos los indicadores siguientes fueron **calculados directamente sobre los microdatos** de la base entregada, con ponderación poblacional:

| Indicador | Valor nacional | Fuente (variable) |
|---|---|---|
| Nivel de actividad física **bajo** (IPAQ) | **51,2%** | `valor_ipaq` |
| Nivel de actividad física alto (IPAQ) | Solo 18,9% | `valor_ipaq` |
| **Exceso de peso** (IMC ≥ 25, autorreporte) | **68,4%** | `p5_11a`/`p5_11b` |
| **Obesidad** (IMC ≥ 30) | **29,8%** | `p5_11a`/`p5_11b` |
| Dos o más **condiciones crónicas** | **40,1%** | `sum_cro_cat` |
| Personas en situación de **discapacidad** | **12,9%** | `discapacidad` |
| Bienestar psicológico (WHOQOL-BREF, 0–100) | 66,6 promedio; **64,7 en mujeres** vs 68,8 en hombres | `BREF_PSI` |

Las brechas son aún más reveladoras que los promedios:

| Segmento | % con actividad física BAJA | % con actividad ALTA |
|---|---|---|
| **Mujeres** | **57,6%** | 12,4% |
| Hombres | 44,5% | 25,8% |
| **Adultos 50–64 años** | **57,0%** | 13,9% |
| **Adultos mayores (65+)** | **63,0%** | **7,1%** |
| Quintil 1 de ingresos | 52,9% | 16,7% |
| Quintil 4 de ingresos | 43,7% | 24,9% |
| **Personas con discapacidad** | **60,8%** | — |

Y el dato que justifica la existencia misma del producto — **la actividad física está asociada a mejor calidad de vida en ambos dominios medidos por la ENCAVI**:

| Nivel IPAQ | Calidad de vida física (BREF_FIS) | Calidad de vida psicológica (BREF_PSI) |
|---|---|---|
| Bajo | 67,7 | 65,4 |
| Moderado | 70,6 | 66,8 |
| **Alto** | **75,7** | **70,3** |

> **Insight estratégico:** el problema de Chile no es de motivación aspiracional (el mercado fitness premium ya atiende al 18,9% activo). El problema es el **51,2% de la población atrapada en inactividad**, concentrada en mujeres, mayores de 50, quintiles bajos y personas con enfermedades crónicas. Ese es nuestro usuario. Nadie está diseñando para él.

### 1.2 Los 4 pain points principales del chileno promedio

#### Pain Point 1 — **Pobreza de tiempo, especialmente femenina**
El 57,6% de las mujeres reporta actividad física baja (13 puntos sobre los hombres) y su bienestar psicológico es 4,1 puntos menor (64,7 vs 68,8 en WHOQOL-BREF). La doble jornada (trabajo remunerado + carga de cuidados no remunerada) fragmenta el día en ventanas de 10–20 minutos, incompatibles con el modelo "1 hora en el gimnasio". **El fitness tradicional está diseñado para un calendario que la mayoría de las chilenas no tiene.**

#### Pain Point 2 — **El cuerpo real: exceso de peso y cronicidad como barrera de entrada**
Con 68,4% de exceso de peso y 40,1% de la población con dos o más condiciones crónicas, la imagen aspiracional del fitness (cuerpos jóvenes, delgados, alta intensidad) **excluye activamente al usuario mayoritario**. El miedo a lesionarse, la vergüenza corporal y la incertidumbre médica ("¿puedo hacer esto con mi hipertensión?") son barreras de primera sesión que ninguna app global resuelve para Chile.

#### Pain Point 3 — **Gradiente socioeconómico y territorial de acceso**
La obesidad alcanza **33,9% en el quintil 1 vs 20,3% en el quintil 5**, y la actividad alta es un tercio menor en Q1 que en Q4. Gimnasios pagados, equipamiento, barrios percibidos como inseguros para caminar o trotar, y planes de datos móviles limitados configuran una **barrera estructural de costo** (dinero, seguridad, conectividad) que el diseño debe absorber, no ignorar.

#### Pain Point 4 — **Envejecimiento inactivo: el precipicio de los 50**
La inactividad escala de 48,1% (30–49 años) a 57,0% (50–64) y **63,0% en 65+**, donde solo el 7,1% logra actividad alta y la calidad de vida física cae a 60,9 puntos (vs ~68 nacional). Sumado al 12,9% de personas con discapacidad (60,8% de ellas inactivas), existe una población masiva para la cual **la interfaz misma — letra pequeña, gestos complejos, lenguaje gringo-fitness — es la primera barrera**.

### 1.3 User Personas hiperrealistas

| | **Persona 1: Carolina** | **Persona 2: Don Sergio** | **Persona 3: Maca** |
|---|---|---|---|
| **Perfil** | Oficinista y madre, 38 años, Maipú (Santiago) | Jubilado, 68 años, Chillán (Ñuble) | Trabajadora de retail, 27 años, Antofagasta |
| **Segmento ENCAVI** | Mujer, 30–49 años, Q2–Q3, trabajadora | Hombre 65+, Q1–Q2, 2+ crónicas | Mujer, 20–29 años, Q2, turnos rotativos |
| **Datos que la/lo describen** | 57,6% de mujeres con IPAQ bajo; BREF_PSI femenino 64,7 | 63% de inactividad en 65+; 40,1% con multimorbilidad; BREF_FIS 60,9 | 43,1% de inactividad en 20–29; exceso de peso 68,9% en mujeres |
| **Contexto** | 1,5 h diarias en transporte público; llega a las 19:30 a cocinar y ayudar con tareas | Hipertenso y con artrosis de rodilla; vive solo; camina al almacén; desconfía de la tecnología | Turnos que rotan semana a semana; vive con su mamá; usa el celular 5+ h/día (prepago, datos limitados) |
| **Frustración central** | *"Para mí el gimnasio es un lujo de tiempo, no de plata"* | *"A mi edad, ¿qué voy a andar haciendo ejercicio? Me da miedo caerme"* | *"Parto motivada y a la semana dos lo dejo. Las apps son puras minas fit en inglés"* |
| **Momento de oportunidad (ventana real)** | 10–15 min post-acostar a los niños; pausa de almuerzo | Mañanas después del desayuno; la caminata al almacén ya existente | Trayectos, pre-turno, días libres impredecibles |
| **Qué necesita del producto** | Rutinas de 10 min sin equipamiento, en living de 3×3 m, con "modo silencio" (niños durmiendo) | Interfaz de letra grande, voz en chileno pausado, ejercicios sentado/con silla, validación médica visible | Retos cortos con amigas, contenido con cuerpos y voces chilenas reales, modo offline que no gaste datos |
| **Métrica de éxito** | 3 sesiones de 10 min/semana sostenidas 8 semanas | Pasar de IPAQ bajo a moderado en 6 meses sin caídas | Retención D30 > 40%; racha flexible sin culpa |

---

## 2. Principios de Diseño de Clase Mundial (UX/UI Core)

### 2.1 Los 4 pilares de diseño

#### Pilar 1 — **Fricción Cero, Ambición Diez**
Cada pantalla, permiso, formulario o segundo de carga es un impuesto que el 51,2% inactivo no está dispuesto a pagar. **Regla de oro: del ícono al movimiento en ≤ 15 segundos.** Onboarding en 3 pantallas, sin registro obligatorio para la primera sesión ("probar antes de crear cuenta"), rutinas descargables para uso offline (crítico para prepago y regiones), y peso de la app < 40 MB.

#### Pilar 2 — **Diseñado para el cuerpo real chileno**
El usuario de referencia **no es el 18,9% activo: es la persona con sobrepeso, sobre 50 años o con una condición crónica**. Esto implica: progresiones que parten de "caminar 5 minutos", biblioteca completa de ejercicios en silla y de bajo impacto, instructores y modelos con diversidad real de cuerpos y edades chilenas, y cero lenguaje de castigo ("quemar", "compensar", "sin excusas" quedan prohibidos en el UX writing).

#### Pilar 3 — **Hiper-personalización local (comuna, clima, cancha)**
La personalización de clase mundial aquí no es solo algorítmica: es **territorial**. La app conoce la comuna del usuario y le propone lo que existe a su alrededor: plazas activas, ciclovías, cerros, costanera, polideportivos municipales y horarios de talleres gratuitos. Ajusta por clima (invierno lluvioso del sur → rutinas indoor; calor nortino → sesiones temprano) y por calendario chileno real (18 de septiembre, veranos, Lota de vida cotidiana).

#### Pilar 4 — **Accesibilidad e inclusión como arquitectura, no como parche**
Con 12,9% de la población en situación de discapacidad y un quinto del target sobre 65 años, la accesibilidad **define el diseño base, no una "versión accesible"**. Si Don Sergio puede usarla, Carolina la usará más rápido. Este pilar se operacionaliza en la sección 2.2.

#### Principio transversal — **El dato es del usuario y para el usuario**
Datos de salud sensibles (peso, condiciones crónicas, ubicación) se tratan bajo consentimiento granular, con explicación en lenguaje simple y opción real de uso anónimo. La confianza es un requisito de retención, no un tema legal.

### 2.2 Lineamientos de accesibilidad (WCAG 2.1, nivel AA como piso)

| Criterio WCAG 2.1 | Lineamiento ÑEQUE | Por qué (dato ENCAVI) |
|---|---|---|
| **1.4.3 / 1.4.6 Contraste** | Contraste mínimo 4.5:1 en todo texto; 7:1 en flujos críticos (inicio de rutina, emergencia) | Presbicia y baja visión prevalentes en el 30%+ del target sobre 50 años |
| **1.4.4 Redimensionar texto** | Tipografía escalable hasta 200% sin pérdida de layout; "Modo Confort" con cuerpo base 20 px activable en un toque | 63% de inactividad en 65+: el primer uso no puede fallar por legibilidad |
| **2.5.5 Tamaño del objetivo** | Áreas táctiles ≥ 48×48 dp en toda la app; ≥ 64 dp en controles de sesión de ejercicio (pausar con la mano transpirada) | Artrosis y temblor esencial frecuentes en población con multimorbilidad (40,1%) |
| **1.2.x Medios alternativos** | Subtítulos en todos los videos, audiodescripción de ejercicios, instrucciones por voz completas (entrenar sin mirar la pantalla) | Personas con discapacidad visual/auditiva dentro del 12,9%; uso en movimiento |
| **2.1.x Teclado / conmutador** | Navegación completa por lector de pantalla (TalkBack/VoiceOver) y switch access | Discapacidad motriz fina |
| **3.1.5 Nivel de lectura** | UX writing en español chileno simple (nivel ~6° básico), sin anglicismos fitness; "elongar" en vez de *stretching* | Diversidad educacional del target (quintiles 1–3 concentran la inactividad) |
| **2.2.x Tiempo suficiente** | Ningún contenido con límite de tiempo no extensible; las rutinas se pausan sin penalización | Adultos mayores y condiciones crónicas requieren ritmo propio |
| **3.3.x Prevención de errores** | Confirmación antes de acciones destructivas; deshacer disponible; formularios con validación en línea y ejemplos | Alfabetización digital heterogénea |
| **Extra (más allá de WCAG)** | "Modo silla" y "modo bajo impacto" como filtros de primer nivel; test de percepción de esfuerzo (escala de Borg simplificada con emojis) en vez de jerga de zonas de frecuencia cardíaca | 60,8% de inactividad en personas con discapacidad; seguridad percibida como barrera #1 en 50+ |

---

## 3. Arquitectura de la Información y Core Features

### 3.1 Mapa del sitio / Navegación principal

Navegación inferior de **4 pestañas + 1 acción central** (patrón validado por Apple Fitness+ y Strava, reducido para carga cognitiva mínima):

```
ÑEQUE
│
├── 🏠 HOY (home por defecto)
│   ├── "Tu movida de hoy" (1 recomendación única, no un catálogo)
│   ├── Anillo de constancia semanal (metas flexibles)
│   ├── Clima + sugerencia territorial ("Buen día para la plaza X")
│   └── Acceso rápido: última rutina · modo silla · modo 10 min
│
├── 🧭 EXPLORAR
│   ├── Rutinas por tiempo (5' / 10' / 20' / 30'+)
│   ├── Rutinas por lugar (living · plaza · consultorio · silla)
│   ├── Rutinas por condición (hipertensión · diabetes · embarazo · artrosis)
│   ├── Colecciones locales ("Cerros de Santiago", "Costanera", "Invierno sureño")
│   └── Buscador con filtros de accesibilidad
│
│         [ ▶ ENTRENAR ]  ← botón central prominente: inicia la
│                            recomendación del día en 1 toque
│
├── 🤝 COMUNIDAD
│   ├── Desafíos por comuna (gamificación territorial)
│   ├── Grupos (familia · amigas · compañeros de pega · club adulto mayor)
│   ├── Eventos gratuitos cercanos (municipales, plazas activas)
│   └── Muro de logros (celebración, nunca ranking corporal)
│
└── 👤 YO
    ├── Mi progreso (constancia > rendimiento)
    ├── Mi salud (integración consultorio / recetas de movimiento)
    ├── Accesibilidad y preferencias (Modo Confort, voz, offline)
    └── Privacidad y datos (control granular)
```

**Principio de arquitectura:** *una decisión por pantalla*. La pantalla "Hoy" no muestra un catálogo (parálisis de elección) sino **una** recomendación calculada, con escape visible a "Explorar" para el usuario autónomo.

### 3.2 Las 4 Killer Features

#### KF1 — **"Movidas de 10"**: micro-rutinas para la pobreza de tiempo
*Resuelve: Pain Point 1 (Carolina) y la barrera de entrada del 51,2% inactivo.*
Biblioteca central de rutinas de **5, 10 y 15 minutos**, sin equipamiento, ejecutables en 2×2 metros, con variantes "modo silencio" (sin saltos, para departamentos y niños durmiendo) y "modo pausa laboral" (ropa de calle, sin transpirar). La ciencia es clara: para pasar de IPAQ bajo a moderado no se necesita 1 hora — se necesita **consistencia acumulable**, y la app suma bloques de 10 min hacia la meta semanal OMS (150 min) de forma visible.

#### KF2 — **"Receta de Movimiento"**: puente con la atención primaria (APS)
*Resuelve: Pain Point 2 y 4 — el miedo clínico como barrera.*
Integración con el ecosistema de salud público: el médico o kinesiólogo del CESFAM puede "recetar" un programa (ej. *hipertensión — nivel inicial — 8 semanas*) mediante un código simple que el paciente ingresa en la app. Cada programa clínico está validado por kinesiólogos, parte con evaluación de seguridad conversacional (no un formulario médico intimidante) y reporta adherencia de vuelta al tratante con consentimiento del usuario. Para el 40,1% con multimorbilidad, esto transforma la app de "gimnasio de bolsillo" a **herramienta terapéutica con respaldo institucional** — la ventaja competitiva que ninguna app global puede copiar.

#### KF3 — **"Mi Barrio se Mueve"**: gamificación comunitaria por comunas
*Resuelve: Pain Point 3 — barreras socioeconómicas, territoriales y de seguridad.*
Los minutos de movimiento de cada usuario suman al **puntaje colectivo de su comuna**, con desafíos intercomunales visibles ("Maipú vs Puente Alto: semana de la caminata") y logros colectivos que desbloquean contenido para toda la comuna. Capa de mapa local con rutas seguras verificadas por la comunidad, plazas con máquinas de ejercicio, talleres municipales gratuitos y eventos. La competencia es **entre territorios, nunca entre cuerpos**: nadie compite contra la influencer fit; tu cuadra compite contra la de al lado, con el sentido de pertenencia barrial profundamente chileno.

#### KF4 — **"Parte Piola"**: onboarding adaptativo por nivel real + modo adulto mayor
*Resuelve: Pain Point 4 y la brecha de género/edad en la primera experiencia.*
El onboarding no pregunta "¿cuál es tu meta fitness?" — pregunta **"¿cuánto te moviste esta semana?"** y calibra desde ahí, con puntos de partida tan bajos como "caminar 5 minutos" celebrados como victoria legítima. Incluye el **Modo Confort** (activable en la primera pantalla): tipografía 20 px+, navegación simplificada de 3 opciones, instrucciones 100% por voz en español chileno pausado, ejercicios en silla como default y botón permanente "llamar a un familiar de apoyo". La familia puede ayudar a configurar la cuenta de forma remota ("Modo Nieto").

---

## 4. Estrategia de Behavioral Design y Gamificación

### 4.1 Marco teórico aplicado: Fogg (B = MAP) sobre datos ENCAVI

El modelo de Fogg establece que un comportamiento ocurre cuando convergen **Motivación, Habilidad (Ability) y un Detonante (Prompt)**. La ENCAVI nos dice exactamente dónde falla cada componente por segmento:

| Componente | Diagnóstico ENCAVI | Estrategia de diseño |
|---|---|---|
| **Motivación** | El bienestar psicológico sube de 65,4 a 70,3 con la actividad — pero el beneficio es invisible a corto plazo | No vender "cuerpo ideal": vender **energía, ánimo y dormir mejor** (beneficios a 2 semanas). Check-in emocional pre/post sesión que hace visible la mejora ("hace 3 semanas tu ánimo post-ejercicio sube ⬆") |
| **Habilidad** | 51,2% en nivel bajo; 68,4% con exceso de peso; 63% de inactividad en 65+ | **Reducir la conducta, no aumentar la motivación** (regla de oro de Fogg): la primera acción pedida es ridículamente pequeña — "ponte de pie y elonga 2 minutos". Escalera de progresión invisible que sube 10% por semana |
| **Prompt** | Ventanas de tiempo fragmentadas e impredecibles (turnos, cuidados) | Detonantes **anclados a rutinas existentes** (hábito ancla): "después de dejar a los niños", "al bajarte de la micro", "después del desayuno". El usuario elige su ancla en onboarding; la notificación llega en ese contexto |

### 4.2 Onboarding conductual (primeros 7 días — el período crítico)

1. **Día 0 — Victoria inmediata:** antes de pedir registro, la app invita a una "movida" de 3 minutos. El usuario termina su primera sesión **antes de crear la cuenta**. (Fogg: éxito temprano → autoeficacia; Nudge: default de acción, no de configuración).
2. **Día 0 — Anclaje:** una sola pregunta conductual: *"¿En qué momento del día te acomoda moverte?"* con opciones contextuales chilenas (antes de la pega, en la colación, después de acostar a los niños, con la once).
3. **Días 1–7 — Regla del "tamaño mínimo creciente":** nunca se propone más del 110% de lo logrado ayer. La meta de la semana 1 es **aparecer 3 veces**, no sumar minutos.
4. **Compromiso público opcional (nudge social):** invitar a 1 persona ("tu compañera de movida") con quien compartir solo la constancia — jamás peso ni fotos.
5. **Fricción de salida honesta:** si el usuario no vuelve al día 4, la app no culpa: ofrece bajar la vara (*"¿Y si probamos con 5 minutos no más?"*).

### 4.3 Nudges y retención de largo plazo

- **Default activo:** la rutina del día ya está elegida y descargada (opt-out, no opt-in). Elegir es opcional; moverse es el camino de menor resistencia.
- **Encuadre de pérdida suave, nunca punitivo:** las rachas son **flexibles (2 comodines semanales)** — la evidencia muestra que las rachas rígidas (Duolingo-style) expulsan justamente al usuario intermitente que la ENCAVI describe. Perder la racha nunca borra el historial: *"Tu constancia total sigue intacta"*.
- **Prueba social territorial:** *"1.240 personas de Maipú se movieron hoy"* — normaliza la conducta en el grupo de referencia real (mi comuna), no contra atletas de Instagram.
- **Refuerzo variable no material:** celebraciones sorpresa (mensajes de voz de figuras queridas del deporte chileno, historias reales de usuarios de tu edad y comuna) en calendario impredecible — el mecanismo de refuerzo intermitente más potente y éticamente limpio.
- **Fresh start effect calendarizado a la chilena:** campañas de reinicio en los hitos culturales reales — 1 de marzo ("marzo, cuenta nueva"), post-18 de septiembre ("¿quedó la escoba? partamos de nuevo, sin culpa"), Año Nuevo.

### 4.4 Notificaciones y recompensas con idiosincrasia chilena (sin ser invasivos)

**Principios de notificación:**

| Regla | Implementación |
|---|---|
| **Máximo 1 notificación conductual/día** | El detonante llega solo en el ancla horaria elegida por el usuario. Cero notificaciones de marketing por defecto |
| **Tono de "compañera", no de sargento** | Chileno coloquial cálido y respetuoso: *"¿Le hacemos empeño 10 minutitos?"* — nunca *"¡No abandones tu meta!"*. Para el Modo Confort, tratamiento de usted: *"Don Sergio, buen día para su caminata"* |
| **Sensible al contexto** | Nunca notificar en horario laboral nocturno (turnos declarados), nunca tras 3 ignoradas seguidas (auto-silencio + pregunta de recalibración semanal) |
| **El silencio también es dato** | Si el usuario desactiva notificaciones, la app se repliega a widgets y al ancla del calendario — respeto antes que re-engagement agresivo |

**Sistema de recompensas (jerarquía de valor):**

1. **Intrínsecas primero:** visualización del bienestar propio (ánimo, energía, sueño autorreportados) correlacionado con constancia — el "porqué" hecho visible.
2. **Identitarias:** insignias con identidad local y humor chileno (*"Puro Ñeque"*, *"Mateo/a del Movimiento"*, *"Vecino/a Estrella"*), coleccionables por comuna y estación del año.
3. **Colectivas:** logros que desbloquean beneficios para la comunidad (la comuna que completa el desafío del mes desbloquea una clase presencial gratuita en su plaza).
4. **Tangibles con socios públicos (fase 2):** convenios con municipios y programas estatales de deporte — entradas a piscinas municipales, descuentos en talleres. **Nunca** recompensas de comida ni de dinero directo (evidencia conductual: desplazan la motivación intrínseca).

---

## 5. Sistema de Diseño (Design System) y Look & Feel

### 5.1 Paleta de colores — "Energía de Cordillera a Mar"

Psicología del color aplicada: necesitamos **activación sin agresividad** (el usuario mayoritario asocia el fitness con exigencia y castigo) y **confianza clínica sin frialdad hospitalaria** (por la integración con salud). La paleta se ancla en el paisaje chileno — reconocible, transversal a clases sociales y generaciones:

| Rol | Color | Hex | Psicología / uso |
|---|---|---|---|
| **Primario — "Cobre Vivo"** | Naranja cobrizo | `#E8622C` | Energía, movimiento, calidez; evoca el cobre chileno y el atardecer. CTA principal (botón ENTRENAR), anillos de progreso |
| **Secundario — "Pacífico"** | Azul profundo | `#0E4C6D` | Confianza, calma, respaldo clínico. Módulo salud (Receta de Movimiento), headers, texto sobre claro |
| **Acento — "Valle"** | Verde vivo | `#3FA66A` | Logro, crecimiento, naturaleza. Estados de éxito, check de sesión completada, contenido outdoor |
| **Neutro cálido — "Arena"** | Hueso cálido | `#F7F3EE` | Fondo base light. Evita el blanco clínico puro; reduce fatiga visual |
| **Neutro oscuro — "Roca"** | Gris azulado oscuro | `#1C2833` | Fondo dark mode y tipografía principal; contraste AAA sobre Arena |
| **Alerta — "Copihue"** | Rojo rosado | `#C8385A` | Solo avisos de seguridad (dolor, síntomas). Nunca para "fallar una meta" — el rojo punitivo está prohibido en el sistema |

**Reglas de aplicación:** Cobre Vivo nunca supera el 10% de superficie por pantalla (activación puntual, no ansiedad); todas las combinaciones texto/fondo validadas ≥ 4.5:1 (los pares críticos alcanzan 7:1); dark mode de primera clase (uso nocturno de Carolina y ahorro de batería en gama media).

### 5.2 Tipografía

| Rol | Fuente | Justificación |
|---|---|---|
| **UI y cuerpo** | **Inter** (variable) | Legibilidad sobresaliente en pantallas de gama media/baja, x-height alta, hinting excelente, open source (costo cero de licencia), soporte completo de español |
| **Display / titulares** | **Lexend** | Diseñada científicamente para reducir esfuerzo lector — coherente con el pilar de accesibilidad; personalidad moderna sin frialdad |
| **Datos y métricas** | Inter tabular (tnum) | Cifras alineadas en gráficos de progreso y cronómetros |

**Escala tipográfica (base 16 px, ratio 1.25 — Major Third):** 13 / 16 / 20 / 25 / 31 / 39 px.
**Modo Confort:** base 20 px, ratio 1.25, interlineado 1.6, peso mínimo Medium (500) — nunca Light en ningún modo. Todo definido en unidades relativas (sp/rem) para respetar la escala del sistema operativo hasta 200%.

### 5.3 Micro-componentes UI — Metodología Atomic Design

#### Átomos
- **Botones:** altura 56 dp (48 dp mínimo absoluto), radio 16 px (amable, no infantil), estados con cambio de color + ícono (nunca solo color). Primario: relleno Cobre Vivo / texto Arena. CTA de sesión: 64 dp con etiqueta + ícono.
- **Iconografía:** trazo 2 px redondeado, estilo outline con relleno en estado activo; metáforas locales donde aporte (cerro para "desafío", plaza para "comunidad").
- **Campos de formulario:** label siempre visible (nunca placeholder-only), altura 56 dp, mensajes de error en texto + ícono bajo el campo.
- **Chips de filtro:** "10 min", "Sin saltos", "En silla", "Sin equipo" — los filtros de accesibilidad son átomos de primer nivel, no opciones avanzadas.

#### Moléculas
- **Tarjeta de entrenamiento:** miniatura con persona real chilena (diversidad de cuerpo/edad obligatoria por pauta editorial) + duración en grande (dato #1 de decisión) + nivel en lenguaje llano ("Para partir", "Ya en ritmo", "Avanzado") + chips de accesibilidad + peso de descarga (transparencia de datos móviles).
- **Anillo de constancia:** un solo anillo semanal (no tres anillos — carga cognitiva); muestra sesiones/meta con comodines visibles; texto central redundante para daltonismo y lectores de pantalla.
- **Check-in de ánimo:** 5 emojis + palabra ("pa' la cagada" queda fuera: registro coloquial pero amable — "bajoneado/a" a "con todo el ñeque"), captura en 1 toque.

#### Organismos
- **Reproductor de sesión:** video protagonista con variante de bajo impacto en picture-in-picture permanente ("si esto te cuesta, haz esto"), instrucción por voz completa, controles gigantes (64 dp), barra de progreso por bloques de ejercicio, pausa sin penalización desde cualquier punto.
- **Gráfico de progreso:** línea de tendencia de constancia semanal (nunca de peso por defecto) con anotaciones de hitos; ejes etiquetados en texto, patrones además de color, resumen en una frase legible por lector de pantalla (*"Te moviste 4 de 7 días, tu mejor semana del mes"*).
- **Mapa "Mi Barrio se Mueve":** capa comunal con pines de plazas, rutas verificadas y eventos; lista paralela accesible (el mapa nunca es el único camino a la información).

#### Plantillas y páginas
- Plantillas de **Hoy / Sesión / Comunidad / Perfil** con slots fijos, lo que permite A/B testing de contenido sin romper consistencia; densidad reducida automática cuando Modo Confort está activo (mismo template, tokens distintos).

**Gobernanza:** design tokens (color, tipo, espaciado en grilla de 8 pt, radios, elevación, duración de animaciones) versionados en código como fuente única de verdad; toda animación respeta `prefers-reduced-motion`; cada componente nace con criterios de aceptación de accesibilidad en su definition of done.

---

## Cierre: la tesis del producto

Apple Fitness+ diseña para quien ya decidió entrenar. Strava, para quien ya compite. **ÑEQUE diseña para el 51,2% de Chile que la evidencia describe con precisión**: la oficinista sin tiempo, el jubilado con miedo a caerse, la joven que abandona a la segunda semana. La ENCAVI no solo nos dio el diagnóstico — nos dio el mapa de diseño: reducir la conducta mínima, hablar en chileno, mover al barrio completo y tratar la accesibilidad como cimiento. Si logramos que un año de uso mueva a una persona de IPAQ bajo a moderado, los propios datos de la encuesta predicen el retorno: **+2,9 puntos de calidad de vida física y +1,4 de bienestar psicológico** — a escala de millones.

---

## Anexo metodológico

- **Base:** microdatos ENCAVI (`encavi2`), n = 16.590 personas de 15+ años, 464 variables.
- **Ponderación:** todas las cifras poblacionales usan el factor de expansión `w_personas_cal`; códigos de no respuesta (8/9/88/99/8888/9999) excluidos del denominador.
- **Actividad física:** clasificación IPAQ (`valor_ipaq`: 1 = bajo, 2 = moderado, 3 = alto).
- **Estado nutricional:** IMC calculado desde peso y talla autorreportados (`p5_11a`, `p5_11b`), con rangos plausibles 30–250 kg y 120–220 cm; el autorreporte tiende a subestimar la obesidad real, por lo que las cifras son conservadoras.
- **Calidad de vida:** dominios físico y psicológico WHOQOL-BREF (`BREF_FIS`, `BREF_PSI`), escala 0–100.
- **Nota:** la asociación actividad física ↔ calidad de vida reportada es transversal (correlación, no causalidad); la literatura experimental respalda la dirección causal utilizada en la tesis de producto.
- **Reproducibilidad:** script de cálculo en [`analysis/encavi_kpis.py`](../analysis/encavi_kpis.py).
