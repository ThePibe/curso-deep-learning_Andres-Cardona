# Preguntas de entrevista del tema 0

Cada respuesta modelo cabe en cinco líneas y lleva los términos en inglés. Entre corchetes, la sección del simulador que la ilustra.

**1. ¿Qué es la neurona de McCulloch y Pitts y en qué se diferencia de una neurona artificial actual?** [Laboratorios 2 y 4]

Es un modelo de 1943 con entradas y salida binarias, un umbral θ fijo y entradas inhibitorias con veto absoluto. No tiene pesos aprendibles (learnable weights): el diseñador fija θ. La neurona actual usa entradas reales, pesos y sesgo (bias) que se aprenden, y una función de activación (activation function) como sigmoide o ReLU. La inhibición pasa a ser un peso negativo que otras entradas pueden compensar.

**2. ¿Qué dice la regla de Hebb y por qué no basta por sí sola?** [Laboratorio 3]

Δw = η·x·y: una conexión se refuerza cuando sus dos extremos se activan juntos («fire together, wire together»). Es local y no supervisada (unsupervised). Con una neurona lineal, en promedio Δw = ηCw, y la norma de w crece exponencialmente porque nada la resta. Requiere normalización; la regla de Oja la añade y hace que w converja a la primera componente principal (principal component).

**3. ¿Qué representa geométricamente una neurona con escalón?** [Laboratorio 4]

Un hiperplano (hyperplane) w·x + b = 0 que divide el espacio de entrada en dos semiespacios. w es el vector normal y apunta hacia donde z crece; b desplaza el hiperplano. z/‖w‖ es la distancia con signo (signed distance). Escalar w y b por una constante positiva no mueve la frontera (decision boundary), pero sí afila la transición si la activación es suave.

**4. ¿Qué significa que un problema sea linealmente separable? Da un ejemplo que no lo sea.** [Laboratorio 5]

Que existe un hiperplano que deja todos los puntos de una clase de un lado y todos los de la otra del otro lado (linearly separable). AND y OR lo son; XOR no. Prueba: (0,1) y (1,0) exigen w₁ + w₂ + 2b > 0, y (0,0) y (1,1) exigen w₁ + w₂ + 2b ≤ 0. De las 16 funciones booleanas de dos entradas, 14 son separables.

**5. Escribe la regla de aprendizaje del perceptrón y explica cuándo converge.** [Laboratorio 6]

ŷ = [w·x + b > 0]; w ← w + η(y − ŷ)x, b ← b + η(y − ŷ). Solo actualiza cuando se equivoca (error-driven). El teorema de convergencia del perceptrón (perceptron convergence theorem) garantiza un número finito de errores si los datos son linealmente separables, acotado por (R/γ)², con R el radio de los datos y γ el margen. Si no lo son, los pesos ciclan sin converger.

**6. ¿En qué se diferencia ADALINE del perceptrón?** [Laboratorio 7]

ADALINE (Widrow y Hoff, 1960) usa la regla delta o LMS (least mean squares): w ← w + η(t − z)x, con el error medido sobre la salida lineal z, antes del umbral. Es descenso de gradiente estocástico (stochastic gradient descent) sobre el error cuadrático. Sigue corrigiendo aunque clasifique bien, y en datos no separables converge a la solución de mínimos cuadrados en vez de oscilar. Es el antecesor directo de entrenar con una función de pérdida (loss function).

**7. ¿Qué pasa si entrenas un perceptrón en XOR?** [Laboratorio 6]

Nunca llega a cero errores, porque no existe un hiperplano que lo separe. Con un orden fijo de ejemplos, los pesos vuelven a valores ya vistos y el entrenamiento entra en un ciclo (cycling). En la práctica se detecta con un número máximo de épocas (epochs) o con la variante pocket, que guarda los mejores pesos vistos.

**8. ¿Qué mostraron Minsky y Papert en 1969 y qué consecuencias tuvo?** [Laboratorio 8]

En *Perceptrons* demostraron que un perceptrón de una capa no calcula XOR ni la paridad (parity), y que predicados globales como la conectividad exigen unidades que vean toda la entrada. No probaron que las redes multicapa (multilayer networks) fallaran, pero nadie sabía entrenarlas. La financiación se fue a la IA simbólica y las redes neuronales vivieron un invierno (AI winter) hasta los ochenta.

**9. ¿Cómo resuelve XOR una red con una capa oculta?** [Laboratorio 9]

Con XOR = AND(OR, NAND): dos neuronas ocultas trazan dos rectas y la de salida combina sus salidas. En el espacio oculto (hidden representation), (0,1) y (1,0) caen en el mismo punto y XOR se vuelve linealmente separable. Es el principio del deep learning: aprender una representación (representation learning) donde el problema sea fácil para una capa lineal.

**10. ¿Por qué no se puede entrenar con gradiente una red con escalones, y qué cambió en 1986?** [Laboratorio 9]

La derivada del escalón es cero en casi todas partes, así que no llega gradiente (gradient) a los pesos ocultos. Rumelhart, Hinton y Williams usaron activaciones derivables (sigmoide) y la regla de la cadena (chain rule) aplicada de la salida hacia atrás: retropropagación (backpropagation). Werbos la había descrito en 1974, pero el artículo de 1986 la popularizó con experimentos.

**11. Una red 2-2-1 con sigmoide no aprende XOR en algunas semillas. ¿Por qué y qué harías?** [Laboratorio 9]

La pérdida no es convexa (non-convex) y con solo dos unidades ocultas hay mínimos locales (local minima) y mesetas donde las unidades se saturan. Soluciones: más unidades ocultas (sobreparametrización, overparameterization), otra inicialización (initialization), ReLU o tanh en lugar de sigmoide, momento (momentum) o Adam, y varias semillas.

**12. ¿Por qué el deep learning despegó en 2012 si la retropropagación existía desde 1986?** [Datos, cómputo y algoritmos]

Coincidieron tres capas. Datos: ImageNet, con 1,2 millones de imágenes etiquetadas para ILSVRC. Cómputo: GPU programables con CUDA. Algoritmos: ReLU, dropout y mejor inicialización, que hicieron entrenables redes profundas. AlexNet bajó el error top-5 de 26,2 % a 15,3 %, y el resultado convenció a la industria.

**13. ¿Qué es un modelo fundacional?** [Después del XOR]

Un modelo preentrenado (pretrained) a gran escala con datos amplios, normalmente con aprendizaje autosupervisado (self-supervised learning), que se adapta a muchas tareas con ajuste fino (fine-tuning) o con instrucciones en el texto de entrada (prompting). El término (foundation model) lo propuso un grupo de Stanford en 2021. Ejemplos: GPT-3, BERT, CLIP y los modelos de patología preentrenados con millones de parches sin etiqueta.

**14. ¿Qué toma prestado la neurona artificial de la biológica y qué deja fuera?** [Laboratorio 1]

Toma la suma de entradas ponderadas en el soma y el umbral: si el potencial de membrana (membrane potential) pasa de unos −55 mV, el axón dispara un potencial de acción (action potential) de tamaño fijo, todo o nada (all-or-none). Deja fuera el tiempo: la neurona real codifica en la frecuencia y el momento de los pulsos (spike timing), integra señales que se desvanecen y tiene sinapsis químicas con dinámica propia. Hodgkin y Huxley (1952) describieron el mecanismo iónico del pulso.

**15. ¿Por qué se normalizan las entradas antes de entrenar?** [Laboratorio 4]

La neurona suma wᵢxᵢ sin saber en qué unidades viene cada xᵢ: una variable en cientos (glucosa en mg/dL) domina a otra en decenas solo por su escala. Con la estandarización (standardization) x̃ = (x − μ)/σ cada variable queda centrada con desviación 1, el resultado deja de depender de la unidad y el descenso de gradiente (gradient descent) converge más rápido, porque la superficie de error es menos alargada.

**16. Con sigmoide y entropía cruzada, ¿cuál es el gradiente respecto a un peso?** [Laboratorio 4]

L = −[y log ŷ + (1 − y) log(1 − ŷ)] con ŷ = σ(z). La derivada respecto a z se simplifica a δ = ŷ − y (la σ′ se cancela), y por la regla de la cadena (chain rule) ∂L/∂wᵢ = δ·xᵢ y ∂L/∂b = δ. Un peso cuya entrada vale 0 no recibe gradiente. Es la misma cuenta que la retropropagación repite capa por capa.

**17. ¿Qué dice la cota de Novikoff y qué no dice?** [Laboratorio 6]

Si los datos son linealmente separables con margen γ y el ejemplo más grande mide R (en el espacio aumentado con el sesgo), el perceptrón hace como máximo (R/γ)² actualizaciones, sea cual sea η y el orden. Es un peor caso: en OR la cota es 27 y el perceptrón suele converger en 3 o 4. No dice nada si los datos no son separables (γ = 0), ni cuánto generaliza la recta encontrada.

**18. ¿Por qué ADALINE sigue cambiando los pesos cuando ya clasifica todo bien?** [Laboratorio 7]

Porque minimiza el error cuadrático medio (mean squared error) sobre la salida lineal z, no el número de errores. Un ejemplo bien clasificado con z = 0.3 y t = 1 todavía aporta error (1 − 0.3)². El perceptrón se detiene en cuanto no hay errores; ADALINE se acerca al mínimo del ECM y termina en una recta más centrada entre las clases.

**19. ¿Por qué un perceptrón con campos receptivos locales no decide si una figura es conexa?** [Laboratorio 8]

Su puntuación es una suma ponderada de lo que ve cada ventana local, así que solo depende de qué parches aparecen y cuántas veces. Con cuatro figuras de dos empalmes (A o B) en los extremos, AA y BB (no conexas) juntas tienen exactamente los mismos parches que AB y BA (conexas) juntas. Entonces s(AA) + s(BB) = s(AB) + s(BA) para cualquier peso, y no puede ser positiva a la derecha y negativa a la izquierda. Minsky y Papert (1969) generalizaron este argumento (connectedness).

**20. ¿Qué quiere decir que una capa ReLU «pliega» el espacio?** [Laboratorio 9]

Una ReLU es lineal a trozos: deja pasar lo que está de un lado de su recta y aplasta a cero lo del otro. Con h₁ = ReLU(x₁ + x₂) y h₂ = ReLU(x₁ + x₂ − 1), el plano se dobla por la recta x₁ + x₂ = 1 y (0, 1) y (1, 0) caen en el mismo punto del espacio oculto (hidden space). Ahí XOR = h₁ − 2h₂ es lineal. Apilar capas ReLU compone pliegues, y el número de regiones lineales puede crecer exponencialmente con la profundidad (depth).

**21. ¿Por qué agregar x₁·x₂ como entrada resuelve XOR con una sola neurona?** [Laboratorio 9]

Porque cambia el espacio, no la neurona. Con z = x₁·x₂ solo (1, 1) sube, y en 3D el plano x₁ + x₂ − 2z = 0.5 deja (0, 1) y (1, 0) de un lado y (0, 0) y (1, 1) del otro: la neurona sigue siendo lineal, pero en (x₁, x₂, z). Es la idea de las características (feature engineering) y de los métodos de núcleo (kernel methods). Una capa oculta hace lo mismo sin que nadie elija la característica: en los cuatro puntos, la h₂ = ReLU(x₁ + x₂ − 1) del pliegue vale exactamente x₁·x₂.
