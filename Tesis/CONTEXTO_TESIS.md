# Contexto esencial de la tesis

Actualizado: 2026-11-25. Resumen persistente de la conversación y comprobación del `main.tex` actual. Leer junto con `AGENTS.md` y `GUIA_ESCRITURA.md`.

## Proyecto y fuentes

- Autor: Saúl Estuardo Nájera Allara, licenciatura en Física Aplicada, USAC/ECFM.
- Tema: caminatas cuánticas discretas en el tiempo (DTQW) en billares, con moneda de dimensión cuatro. Investigación principalmente mediante simulaciones en Wolfram Mathematica.
- Proyecto: `/Users/saul/Desktop/EPS_QW/Tesis`; fuente `main.tex`, bibliografía `ref.bib`, figuras `Imgs/`, PDF `main.pdf`.
- Asesores: José Alfredo de León (JA, `\janote`), Carlos Francisco Pineda Zorrilla (CP, `\cpnote`), Rodolfo Samayoa. Las notas `\snnote` son de Saúl.
- Investigación: `/Users/saul/Desktop/EPS_QW/Chaos_Results/main.tex` y PDF correspondiente. La sección I contiene el modelo.
- Derivación analítica provisional, actualizable por el usuario: `/Users/saul/Desktop/ChatGPT/QWProgramming/analítica1D/derivacion.tex` y `derivacion.pdf`.
- Presentación previa: `/Users/saul/Desktop/ChatGPT/QWProgramming/presentaciones/espectro_bloques.pdf`. Las figuras de intervalos de L1 están en el subdirectorio `Imgs` de esa carpeta.
- Referencia de escritura indicada originalmente: `/Users/saul/Desktop/Libros/QM/schimel-2012-writing_science-whole-book.pdf`. La existencia con ese nombre exacto no se confirmó en la revisión de 2026-11-17; buscar el nombre actual si hace falta.
- Artículo ya añadido a `ref.bib`: Aharonov, Ambainis, Kempe y Vazirani, *Quantum walks on graphs*, STOC 2001, pp. 50–59, DOI `10.1145/380752.380758`. Clave `aharonov2001quantum`; versión consultada https://arxiv.org/abs/quant-ph/0012090v2 (revisión de 2002). Su sección 3.1 sirve de fundamento para moneda + desplazamiento.

## Historia científica y estructura

Pregunta actual de la tesis: cómo emerge el caos cuántico en DTQW sobre billares con moneda 4D. La comparación muestra que la elección de moneda influye fuertemente en las firmas espectrales; la geometría por sí sola no determina los resultados de los casos estudiados. Las monedas que conservan sectores horizontal y vertical permiten una solución espectral por caminatas 1D para cualquier geometría dentro del modelo reflectante.

Capítulos actuales, comprobados en `main.tex` (títulos aprobados; no cambiar por iniciativa propia):

1. Introducción.
2. Caminatas cuánticas discretas en billares.
3. Caos cuántico e indicadores espectrales.
4. Integrabilidad con monedas diagonales por bloques.
5. Huellas de caos cuántico en billares (título actual; antes fue «Firmas…»).
6. Poder coherente L1 de la moneda y firmas espectrales.
7. Conclusiones.

Capítulo 4: 4.1 «Descomposición de la caminata bidimensional en caminatas unidimensionales»; 4.2 «Derivación del espectro 1D y ausencia de firmas caóticas»; 4.3 «Análisis espectral», centrada en las eigenfases distintas de una caminata en Sinaí.

## Modelo y convenciones

- Sitios accesibles `Omega` subconjunto finito de Z², N sitios. Espacio total Hc tensor Hp, dimensión 4N; kets en orden moneda–posición: `|c,v>`.
- Orden interno `{R,L,U,D}`. Coin homogénea y constante en el tiempo. Un paso: `U = S(C tensor I_p)`.
- Convención tipográfica aprobada: etiquetas de dirección R, L, U y D en letra recta (`\mathrm`), al igual que los subíndices abreviados h y v de las monedas y estados. El operador U, la coordenada v y los coeficientes siguen en cursiva.
- En el interior, S cambia la posición un sitio conservando dirección. Si el vecino está fuera de Omega, permanece en el mismo sitio e invierte dirección (`R <-> L`, `U <-> D`) sin fase adicional. No es una reflexión especular continua sobre una tangente curva.
- Moneda por bloques en esa base: `C = C_h directsum C_v`, ambos en U(2). No intercambia sectores horizontal y vertical.
- En 4.1 se usa `H_y^{horizontal}`, `H_x^{vertical}`, y bases B correspondientes, con coordenadas fijadas explícitamente (`y=y_0`, `x=x_0`). La base completa concatena las bases de todas las filas horizontales y luego de todas las columnas verticales.
- Los estados de cada base se ordenan por coordenada espacial creciente y luego por dirección en cada sitio: R,L en filas; U,D en columnas. Cada estado total aparece una vez.
- La invariancia se escribe mediante estados: `psi en H -> U psi en H`, porque al asesor le resulta incómoda la notación `U H subset H`.
- Invariancia + ortogonalidad implican `⟨b'|U|b⟩=0` para estados de distintos subespacios; eso justifica los ceros de la matriz por bloques. La ortogonalidad por sí sola no basta para anular elementos de U.
- Se aceptó una aclaración breve: «Si la fila o columna no es conexa, cada una de sus componentes conexas evoluciona de forma independiente, debido a la reflexión en sus extremos». La separación por filas/columnas sigue siendo válida; al usar el espectro de un intervalo reflectante, resolver cada componente conexa por separado. No centrar toda la sección en este detalle ni reintroducir una maquinaria formal de «tramos».
- La sección 4.1 ya incluye el miniresumen y la figura de la geometría de Sinaí solicitados por CP. La figura muestra una fila y una columna destacadas.

## Derivación 1D de 4.2

Se consideran n sitios consecutivos j=1,...,n, dos direcciones internas y la misma reflexión en ambos extremos. Notación acordada recientemente: `U_{1D}` para evolución 1D, `U_0` para moneda sin fase global; se conserva `S_n` para el shift. Evitar `U_n(C)` y `U_{n,0}` en texto nuevo. No usar «tramo» en la prosa; las etiquetas LaTeX antiguas con esa palabra se conservaron para no romper referencias.

Moneda y fase:
`C = exp(i alpha) C_0`, `C_0 = [[a,b],[-b*,a*]]`, `|a|²+|b|²=1`.
`U_{1D}=exp(i alpha) U_0`; resolver `U_0 psi=mu psi` y recuperar `lambda=exp(i alpha) mu`.
Estado: suma_j `R_j|R,j> + L_j|L,j>`.

Recurrencias interiores:
`mu R_{j+1}=a R_j+b L_j`, j=1,...,n-1.
`mu L_{j-1}=-b* R_j+a* L_j`, j=2,...,n.
Bordes: `mu R_1=-b*R_1+a*L_1`; `mu L_n=aR_n+bL_n`.
Amplitudes auxiliares `L_0=R_1`, `R_{n+1}=L_n` incorporan los bordes sin añadir sitios físicos.

Para a distinto de 0:
`w_j=(R_j,L_{j-1})^T`, `w_{j+1}=T(mu)w_j`,
`T=(1/a*) [[mu^{-1},b],[b*,mu]]`.
T propaga un perfil espacial para un eigenvalor propuesto; no es el operador temporal.
Borde izquierdo: `w_1=R_1 e_+`, `e_+=(1,1)^T`.
Borde derecho: `e_-^T T(mu)^n e_+=0`, `e_-=(1,-1)^T`.

Escribir `a=A exp(i phi)`, A=|a|>0, y `T=exp(i phi) Ttilde` da det Ttilde=1. Cayley–Hamilton y los polinomios de Chebyshev de segunda especie (`mathsf U`, distintos del operador U) dan la condición:
`mathsf U_{n-1}((mu+mu^{-1})/(2A)) (mu^{-1}-mu+2i Im(b)) = 0`.

Espectro físico:
- Banda: `lambda_{m,+/-}=exp(i alpha) exp(+/- i arccos(|a| cos(pi m/n)))`, m=1,...,n-1.
- Adicionales: `lambda_{ext,+/-}=exp(i alpha) [i Im(b) +/- sqrt(1-Im(b)^2)]`, independientes de n.
- Llamarlos «adicionales». No llamarlos universalmente «estados de borde»: su localización depende de la moneda.
- Para a distinto de 0 hay 2n valores distintos. El texto actual ya indica la completitud para a distinto de cero y que para n=1 solo quedan los adicionales. El caso a=0 se discutió en el chat mediante resolución directa y sigue pendiente en el documento. No afirmar que la transferencia cubre a=0, pues divide entre a*.
- Para reconstruir el espectro del billar, reunir valores de filas/columnas (o sus componentes conexas) contando multiplicidades. Filas con el mismo bloque comparten su fase; C_h y C_v pueden tener fases distintas. Los valores adicionales se repiten entre componentes aunque cambien las longitudes.
- «Integrabilidad» se usa por acuerdo con los asesores en el sentido de solubilidad espectral exacta. Esto no demuestra por sí solo estadística poissoniana universal. El análisis estadístico corresponde a los resultados que se aporten, incluyendo 4.3.

## Plazos y etapa actual (2026-11-29)

- Fecha límite: enero de 2027. Objetivo: avanzar todo lo posible antes de que termine 2026.
- Etapa actual: corrección de la sección 4.3. Saúl quiere añadir el caso del billar triangular y el caso de Poisson.
- Decidido: no aclarar en la tesis las convenciones del código (orden del producto tensorial, orden de la moneda), porque el código no forma parte del trabajo de tesis.
- Pospuesto hasta nuevo aviso: el muestreo de las fases de `upu` (cap. 5) y dónde va la solución exacta de Grover en el rectángulo.
- Sección 4.3, aprobado por Saúl: comparar el billar de Sinaí y el triangular (0 ≤ y ≤ x ≤ L; el Sinaí es ese mismo triángulo sin el cuarto de disco). En cada billar se promedian las estadísticas sobre un conjunto de monedas aleatorias COE(2) ⊕ COE(2), lo que da un P(s) y un SFF por billar. Las figuras `*_RotationsCoin` no se usarán para la comparación.
- Estructura de la 4.3 propuesta por Saúl: (1) degeneraciones y por qué no es inmediato obtener Poisson; (2) por qué un Sinaí y un triángulo, y qué tratamiento numérico se aplicó; (3) figuras; (4) párrafo de discusión.

### Inicio del capítulo 5 (2026-12-02)

- Etapa: Saúl empieza la redacción del capítulo 5. La 4.3 queda pendiente solo de la revisión de Carlos.
- Esqueleto actual: 5.1 con dos párrafos y notas de JA; 5.2 (rectángulo y Sinaí) y 5.3 (IPR) todavía son indicaciones con figuras provisionales.
- Notas pendientes de JA en 5.1: «separa» mal redactado; no es solo estadística espectral (también IPR); especificar que el Sinaí es el desimetrizado (un octavo); matriz de Grover explícita; notación más formal que `g`/`upu`; justificar por qué se eligieron esas dos monedas; «correlaciones de largo alcance» para el SFF; remitir al cap. 3 (hoy vacío) y dejarse una nota allí.
- Notas de CP: 5.2 tiene demasiadas figuras para lo que dice (basta con dos conjuntos de densidades); 5.3 debe incluir eigenfunciones representativas (familias aleatorias y una zona ordenada en Grover de Sinaí).
- Discrepancia detectada: 5.1 dice que las fases de `upu` se muestrean «de una distribución de Poisson», pero en el código (`RandomMatrix["p"]`) son cuatro fases independientes uniformes en [0, 2π). El tema del muestreo sigue pospuesto por Saúl; solo se le señaló.

- Decisión de Saúl (2026-12-02): por ahora solo se trabaja la 5.1, atendiendo las notas de JA; las demás secciones se desarrollan conforme lleguen correcciones.
- Motivación de las monedas, según Saúl: Grover es fija (no se muestrea de un ensamble), se ha estudiado en la literatura en varios contextos (en particular por la localización que induce) y da estadística próxima a Poisson en el rectángulo y próxima a COE en el Sinaí. `upu` parte de una moneda diagonal, caso particular de diagonal por bloques, y la conjugación por V ∈ CUE(4) la vuelve una moneda que acopla direcciones horizontales y verticales; ese cambio basta para que aparezca caos en el Sinaí.
- Propuesta entregada en el chat (pendiente de que Saúl la incorpore): notación G (Grover) y Λ̃ = VΛV† (Λ diagonal); etiqueta `cap:caos-indicadores` para el cap. 3, con una `\snnote` de preliminares; cita de localización de Grover en 2D (Inui, Konishi y Segawa, PRA 69, 052323, 2004) pendiente de verificar antes de añadirla a `ref.bib`.

- 5.1, acuerdos (2026-12-02): el billar se sigue llamando «un octavo del billar de Sinaí» (no «desimetrizado»), por consistencia con la 4.3. JA autorizó borrar sus `\janote` una vez atendidas, así que en esta ronda el texto corregido se entrega sin ellas.

### Estado de la 4.3 (2026-11-30): redacción completa en `main.tex` y compila sin errores

Párrafos: pregunta → billares y figura de geometrías → método → figura de resultados (`fig:bloques-billares-coe`) → discusión → cierre. La figura de resultados tiene tres paneles: P(s) sin unfolding (s en radianes, archivo `BlockDiagonal_Billards_Ps_NOunfold_COEs_Analytical.pdf`), P(s) desplegada y SFF. La discusión explica que, sin unfolding, la densidad no uniforme hace que P(s) parezca exponencial; con unfolding aparece un déficit de espaciamientos pequeños. Conclusión (anterior; ver «Correcciones de CP»): semejanza parcial con Poisson. Pendiente: que Carlos revise la figura nueva y el argumento del SFF (solo alcanza la referencia RMT para τ ≳ 0.3), y responder su `\cpnote` sobre el análisis con y sin unfolding.

### Correcciones de CP a la 4.3 (recibidas por correo, 2026-12-06)

- Figura `fig:bloques-billares-coe` (6 paneles): en los paneles sin unfolding, normalizar el área y la variable s (s dividido entre el espaciamiento medio). Quitar los bordes negros de las barras. No repetir «Triángulo» y «Sinaí» en cada fila. Poner la referencia de Poisson en todos los paneles. Mejorar la estadística y fijar el mismo número de bins en los cuatro paneles de P(s).
- Caption: según CP, «desplegado» no es el término correcto.
- Discusión: CP sí ve cierta repulsión de niveles, mientras que el texto dice que no hay. Lo quiere platicar.
- CP propone ver el espectro de una sola línea (caminata 1D). Queda para platicarlo con calma.
- Pendiente: los comentarios de Saúl sobre estas correcciones.
- Hecho (2026-12-06), con permiso de Saúl para editar `TesisFigs.nb`: se rehízo la figura con 64 realizaciones COE(2) ⊕ COE(2) (SeedRandom[2026]), las mismas para las tres filas; L = 170, R = 85. D (eigenfases distintas) es igual en todas las realizaciones: 35 752 en el triángulo y 25 308 en el Sinaí. Sin unfolding, los espaciamientos se dividen entre 2π/D. Bins de 0.1 hasta s = 4, sin bordes, Poisson en todos los paneles y títulos solo en la fila superior. Subsubsección nueva «Figura 4.3 con correcciones de CP» en `TesisFigs.nb`; respaldo en `TesisFigs.before_fig43_CP.20261206.nb.bak`. Se sobrescribieron los tres PDF de `Imgs/` con los mismos nombres.
- Resultado: P(s) con unfolding tiene P(0) ≈ 0.48 y un máximo cerca de s ≈ 0.6 (repulsión parcial, como dice CP). El SFF baja a ≈ 0.5 en τ ≈ 0.3; para τ > 0.4 el del triángulo sigue al COE y el del Sinaí queda entre COE y CUE. Antes, el notebook tenía nReal = 10, aunque el caption decía 16.
- Texto actualizado (2026-12-06): Saúl incorporó el caption nuevo («con unfolding» en lugar de «desplegado»). Claude editó, a pedido de Saúl, la discusión, el método (64 realizaciones, sin «despliegan»), el cierre de la 4.3 y el párrafo 1 de la 5.1. Conclusión vigente: las eigenfases distintas tienen una estadística intermedia entre Poisson y RMT, con repulsión parcial (P(0) ≈ 0.5), pero sin las firmas de caos consideradas, porque P(0) ≠ 0 y el SFF no sigue a RMT a tiempos cortos. El triángulo y el Sinaí se comportan de forma cualitativamente igual. El título de la 4.2 («…y ausencia de firmas caóticas») no se tocó; está aprobado.

### Avance de la redacción de la 4.3 (2026-11-30, histórico)

Dinámica acordada: Claude entrega el código LaTeX en el chat (bloques `text`) y Saúl lo incorpora a `main.tex`. Se trabaja párrafo por párrafo.

- **Párrafo 1, aprobado e incorporado por Saúl.** Contenido: integrabilidad como solubilidad del espectro; degeneraciones (caminatas de igual longitud con el mismo bloque tienen espectros idénticos; las de distinta longitud comparten los eigenvalores adicionales y los de banda con el mismo cociente m/n); conjetura de Berry y Tabor (`\cite{berry1977level}`) para sistemas cuyo análogo clásico es integrable; "no es inmediato que se obtenga esa distribución, aun después de eliminar las degeneraciones"; cierre: se examina en qué medida los espaciamientos entre las eigenfases distintas se aproximan a la exponencial. Saúl quitó la oración sobre la correlación entre espectros; no volver a proponerla.
- **Párrafo 2, borrador pendiente.** Indicaciones de Saúl: no decir "el mismo marco"; ser breve con la construcción de los billares; no mencionar integrabilidad ni caos clásicos. Último borrador: el Sinaí es el billar que se usa en el resto del trabajo y el triángulo se obtiene al omitir su corte circular; en el triángulo ninguna fila repite la longitud de otra, ni ninguna columna, así que no hay espectros idénticos; en el Sinaí, el corte hace que algunas filas tengan la misma longitud. Pie de figura breve: "Sitios accesibles de los billares triangular (izquierda) y de Sinaí (derecha)."
  - Verificado con L = 60, R = 30 (figura de geometrías): el triángulo tiene 1891 sitios y ninguna longitud repetida; el Sinaí tiene 1514 sitios, ninguna columna repetida y 22 de las 61 filas repiten la longitud de otra.
- **Párrafo de método, borrador pendiente.** Realizaciones de C_h y C_v muestreadas de forma independiente del COE(2); eigenfases obtenidas de `BlockDiagonalWalkSpectrum` (falta confirmar si usa las fórmulas analíticas o diagonaliza); tolerancia 10^-10 para agrupar eigenfases coincidentes y conservar un representante; unfolding con `UnfoldCircular` (ajuste de Fourier de 25 armónicos, espaciamiento medio uno); P(s) con los espaciamientos de todas las realizaciones; SFF por realización, promediado sobre el conjunto y suavizado con un promedio móvil en τ (τ en unidades del tiempo de Heisenberg).
- **Código corregido (2026-11-30), lo tiene Saúl en su notebook.** Antes, las realizaciones compartían monedas (pares i, i+1) y el SFF se calculaba sobre los espaciamientos en lugar de las fases. Ahora hay 16 pares disjuntos de monedas COE(2), los mismos para los dos billares; cada realización guarda sus eigenfases distintas; P(s) se obtiene con `QWPs[..., ReturnData -> True]` y el SFF con `QWSFF[..., ReturnData -> True]`, que hacen el unfolding; K(τ) se promedia sobre las realizaciones y se suaviza con `TimeAveragedSFF` (ventana: 2 % de D); referencias Poisson, COE y CUE. El cálculo usa L = 200 (triángulo: R = 0).
- **Datos que faltan para cerrar el párrafo 2 y el de método:** R del Sinaí en el cálculo, D promedio por billar, número de realizaciones definitivo y cómo obtiene las eigenfases `BlockDiagonalWalkSpectrum`.
- **Después:** figura de resultados (sugerencia: 2×2, con el triángulo y el Sinaí lado a lado, P(s) desplegada arriba y SFF abajo; decidir si se mantiene P(s) sin unfolding) y párrafo de discusión (describir el déficit cerca de s = 0 y el SFF; no mencionar Farey).

## Por chequear después (NO incluir en el texto de la tesis)

- Posible explicación del déficit cerca de s = 0 en la 4.3. Las eigenfases de banda distintas de un bloque son imágenes monótonas de las fracciones reducidas m/n, mediante ±arccos(|a| cos πm/n). En el triángulo, las filas y las columnas tienen longitudes 1, …, L+1, así que cada bloque reproduce la sucesión de Farey, cuyos huecos normalizados no bajan de 3/π² ≈ 0.30 (Hall, 1970). La superposición de los dos bloques llena en parte los espaciamientos pequeños, pero no al nivel de Poisson. Comprobación preliminar con las fórmulas analíticas (L = 60, monedas SU(2) aleatorias, unfolding local con artefactos en los bordes de banda): fracción con s < 0.3 de 0.11 a 0.13, frente a 0.26 de Poisson. [estimado] Falta un unfolding correcto y el caso del Sinaí. Consultar con los asesores antes de usarlo.
- Resultado del 2026-11-30 (L = 170, R = 85, 16 realizaciones COE(2) ⊕ COE(2)): P(0) ≈ 0.55 en ambos billares, cercano al valor de 1/2 que se esperaría al superponer dos sucesiones con hueco (Berry–Robnik con dos componentes iguales). [supuesto] No verificado.
- Resultados de la 4.3 en la misma fecha: el SFF baja hasta ≈0.5 en τ ≈ 0.3 y luego sube hacia 1. En el triángulo queda cerca de la curva COE; en el Sinaí, ligeramente por debajo hasta τ ≈ 1.2. La descripción anterior ("fluctúa alrededor de 1", "semejanza parcial con Poisson") venía de un error en el código (el SFF se calculaba sobre los espaciamientos). Esto pone en duda el "ausencia de firmas caóticas" del título de la 4.2; se le señaló a Saúl.

## Estado comprobado del capítulo 4

- La sección 4.2 contiene la versión condensada de la derivación, con referencias cruzadas y cierre sobre solubilidad espectral. La reconstrucción del espectro con multiplicidades se explica en palabras.
- Por acuerdo con Saúl y su asesor, la sección 4.3 presenta una sola figura de Sinaí. La figura usa BlockDiagonal_Sinai_Ps_COEs_Analytical.pdf y BlockDiagonal_Sinai_SFF_COEs_Analytical.pdf. La moneda se compone de dos bloques COE de 2 por 2. Ambos indicadores usan una copia por eigenfase coincidente. P(s) se muestra con y sin unfolding, y el SFF promediado se muestra para el espectro desplegado. El resultado descrito es una semejanza parcial con Poisson. La figura está acordada y la redacción queda pendiente de aprobación del asesor.
- En una versión anterior se analizaba el espectro con multiplicidades. Las fracciones de espaciamientos nulos eran 96,1 % en el rectángulo y 48,2 % en Sinaí para aquella configuración. Con la normalización K(t)=|sum_j exp(i t phi_j)|²/N, el promedio a tiempo largo sobre tiempos enteros para las eigenfases originales es sum_j m_j²/N, donde m_j es la multiplicidad de cada eigenfase distinta. K=1 corresponde al espectro sin degeneraciones con esa normalización. Los gráficos muestran un promedio móvil en un intervalo finito.

## Discusión actual sobre estadística de Poisson

Resultados y distinciones establecidos en el chat:

- Si se conservan las multiplicidades, N eigenfases totales y D distintas producen N−D espaciamientos circulares nulos. Una fracción positiva de ceros aporta un átomo en s=0, mientras que la distribución exponencial de media uno P(s)=exp(−s) es continua. Un unfolding que preserve las coincidencias no elimina ese átomo. La solubilidad espectral exacta y la invariancia de los subespacios tampoco implican independencia estadística entre los espectros.
- Para examinar solo las eigenfases distintas, se acordó agrupar las coincidencias en el círculo con tolerancia, conservar una copia por eigenfase, ajustar el unfolding a esa lista y normalizar los espaciamientos circulares a media uno. Como comparación, se pueden normalizar los espaciamientos de esa misma lista sin unfolding. En Mathematica, QWPoissonComparison recibe las eigenfases originales en radianes. Internamente llama a QWPs para hacer unfolding. Si se le pasan niveles previamente devueltos por UnfoldCircular, los interpreta como ángulos módulo 2 Pi, altera el orden y vuelve a aplicar unfolding.
- Prueba con un billar triangular aportada por Saúl: 2120 eigenfases distintas de 3444. El histograma obtenido al introducir las eigenfases originales presenta un déficit de espaciamientos pequeños frente a la exponencial. El histograma visualmente cercano a la exponencial se obtuvo con la entrada ya desplegada y no sirve como evidencia.
- Ejemplo teórico discutido en el chat: en un cuadrado de n por n, asignar a cada caminata 1D de una fila o columna una moneda proporcional a la identidad con fase aleatoria independiente. Cada caminata aporta 2n eigenfases equiespaciadas, con un desplazamiento aleatorio. Al superponer M=2n caminatas, la probabilidad de que un espaciamiento circular normalizado exceda s es (1−s/M)^(M−1) para 0≤s≤M, y tiende a exp(−s). Esto demuestra convergencia para la distribución marginal de espaciamientos. El patrón se repite en cada intervalo de longitud pi/n y el ejemplo requiere un operador moneda dependiente de la posición.

Pregunta abierta para retomar: ¿se puede obtener una ley exponencial de espaciamientos mediante una familia de billares con una misma moneda espacialmente homogénea C_h ⊕ C_v? Especificar si se incluye el espectro con multiplicidades o solo las eigenfases distintas. En el modelo homogéneo, los eigenvalores adicionales se comparten dentro de cada orientación y las eigenfases de banda también coinciden cuando se repiten fracciones m/n para distintos tamaños. Falta determinar si alguna familia de geometrías y monedas permite obtener la ley buscada dentro de ese modelo.

## Otros resultados y figuras

- Cap. 5: se consideran Grover `g` y `upu` (diagonal conjugada por una unitaria). Rectángulo: g próxima a Poisson, upu próxima a COE. Sinaí: g próxima a COE, upu próxima a CUE. Son comparaciones de estadísticas, no pruebas automáticas de una simetría.
- Indicadores usados: DoS, P(s), SFF e IPR. No se empleará el cociente de espaciamientos P(r). Las figuras originales de intervalos L1 lo incluían; se excluyó ese panel al insertarlas.
- IPR: distinguir eigenestados frente a eigenfase de evolución temporal. Los archivos IPR disponibles inicialmente correspondían a eigenestados frente a eigenfase.
- L1: poder coherente en la base de direcciones. No equivale específicamente a acoplamiento horizontal–vertical ni basta para diagnosticar caos; Grover es un ejemplo relevante con L1=1 y comportamiento integrable en el rectángulo.
- Cap. 6 tiene dos figuras: rectángulo y Sinaí, cada una reúne intervalos 0–0.1 y 0.9–1 con un único caption. Archivos copiados en Imgs: `Mixing_Rect_Interval_0_01.pdf`, `Mixing_Rect_Interval_09_10.pdf`, `Mixing_Sinai_Interval_00_01.pdf`, `Mixing_Sinai_Interval_09_10.pdf`. Paneles visibles: distribución de fases, P(s), SFF.
- CP tiene notas recientes sobre sintetizar figuras del cap. 6 y continuar la investigación. No asumir que los paneles provisionales son resultados finales.
