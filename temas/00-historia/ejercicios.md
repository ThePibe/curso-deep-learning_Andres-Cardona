# Ejercicios del tema 0: de la neurona al XOR

Tres niveles: cálculo a mano, código y análisis. Convención del tema: la neurona con escalón da 1 si z = w·x + b > 0.

## Nivel 1. Cálculo a mano

1. **McCulloch y Pitts.** Una neurona tiene tres entradas: x₁ y x₂ excitatorias, x₃ inhibitoria, y θ = 2. Escribe su tabla de verdad completa (8 filas). ¿Qué función lógica calcula cuando x₃ = 0?
2. **Diseño con umbral.** Con una sola neurona de McCulloch y Pitts y dos entradas, construye x₁ AND NOT x₂. Indica el tipo de cada entrada y θ.
3. **Recta de decisión.** Para w = (2, −1) y b = −0.5: dibuja la recta w₁x₁ + w₂x₂ + b = 0 en el cuadrado [0, 1]², marca hacia dónde apunta w y clasifica los cuatro puntos booleanos. ¿Qué compuerta resulta?
4. **Distancia con signo.** Con los mismos w y b, calcula z y z/‖w‖ para el punto (0.5, 0.5). ¿De qué lado de la recta está y a qué distancia?
5. **Un paso de perceptrón.** Parte de w = (0, 0), b = 0, η = 0.5. Presenta los ejemplos de OR en el orden (0,0), (0,1), (1,0), (1,1) y escribe w y b después de cada uno. ¿Cuántos ejemplos de la primera época están mal clasificados?
6. **Un paso de ADALINE.** Desde w = (0, 0), b = 0, η = 0.1, con t ∈ {−1, +1}, aplica la regla delta al ejemplo x = (1, 1) de AND (t = +1). Compara el cambio con el que haría el perceptrón sobre el mismo ejemplo.
7. **XOR no es separable.** Reproduce la prueba algebraica del laboratorio 5 para XNOR (la negación de XOR): escribe las cuatro desigualdades y llega a la contradicción.
8. **Contar funciones.** ¿Cuántas funciones booleanas de 3 entradas existen? Si 104 son separables, ¿qué porcentaje queda fuera del alcance de una neurona?
9. **Normalizar.** Con las medias y desviaciones del caso clínico (edad 50 ± 15 años, glucosa 100 ± 25 mg/dL, IMC 27 ± 5), normaliza al paciente de 62 años, 145 mg/dL y 31 kg/m². Con w = (0.8, 1.2, 0.6) y b = −0.5, calcula z y σ(z).
10. **Un paso de gradiente.** Con el mismo paciente, etiqueta y = 0 y η = 0.5, calcula δ = ŷ − y, los tres ∂L/∂wᵢ = δ·xᵢ y los pesos nuevos. Comprueba que la entropía cruzada baja (de 2.84 a 0.79).
11. **La cota de Novikoff en OR.** En el espacio aumentado x̃ = (x₁, x₂, 1), calcula R. Comprueba que la recta x₁ + x₂ − 0.5 = 0 separa OR y calcula su margen en el espacio aumentado. El margen máximo es γ = 1/3: ¿qué cota (R/γ)² da? Compárala con las actualizaciones que hace el laboratorio 6.
12. **Paridad de 3 bits.** Demuestra que la paridad de 3 bits no es linealmente separable: suma las desigualdades de los cuatro puntos con un número impar de unos y las de los cuatro con un número par, y llega a una contradicción.
13. **El pliegue.** Con h₁ = ReLU(x₁ + x₂) y h₂ = ReLU(x₁ + x₂ − 1), calcula (h₁, h₂) y ŷ = h₁ − 2h₂ para los cuatro puntos booleanos. ¿Qué pasa con (0.5, 0.5) y con (0.2, 0.8)? Explica por qué toda la cuadrícula del laboratorio 9 cae sobre una línea quebrada.
14. **XOR levantado.** Con z = s·x₁·x₂, calcula x₁ + x₂ − 2z para los cuatro puntos booleanos con s = 0, 0.5 y 1. ¿Desde qué valor de s el plano x₁ + x₂ − 2z = 0.5 clasifica bien los cuatro? Comprueba que h₂ del ejercicio 13 coincide con x₁·x₂ en las esquinas, y compruébalo también con `xor_levantado`, `lado_del_plano` y `xor_plegado` de `desde_cero.py`.

## Nivel 2. Código

Usa solo NumPy. Las pruebas de referencia están en `tests/test_historia.py`.

1. Completa los cuatro pasos de `pista/` y comprueba cada uno con `python pista/paso_NN.py`.
2. Escribe `entrenar_adaline(X, t, eta, epocas)` y grafica el error cuadrático medio por época para AND, OR y XOR. ¿A qué valor tiende en XOR?
3. Implementa la regla de Hebb y la de Oja para una neurona lineal con datos gaussianos en 2D de covarianza conocida. Verifica que, con Oja, w converge al vector propio principal de la covarianza (compara con `np.linalg.eigh`).
4. Reproduce el conteo del recuadro del laboratorio 8: cuenta las funciones separables de 2 y 3 entradas con `es_linealmente_separable` y mide cuánto tarda. ¿Por qué no es viable para n = 6?
5. Escribe una red 2-2-1 con sigmoide y entropía cruzada, sin autograd, y entrénala en XOR con 20 semillas distintas. ¿En cuántas se estanca? Repite con 3 y con 4 neuronas ocultas.

## Nivel 3. Análisis

1. **Orden de presentación.** En el laboratorio 6, el perceptrón sobre XOR entra en un ciclo. ¿El ciclo depende del orden de los ejemplos? Pruébalo con dos órdenes distintos y explica por qué el teorema de convergencia no dice nada aquí.
2. **Inhibición absoluta frente a pesos negativos.** Da un ejemplo de función que una neurona de McCulloch y Pitts calcula con una entrada inhibitoria y que una neurona moderna con un peso negativo calcula de otra manera. ¿Qué gana y qué pierde cada modelo?
3. **El espacio oculto.** En la red entrenada del laboratorio 9, describe en tus palabras qué hacen las dos neuronas ocultas al final del entrenamiento. ¿Coinciden con OR y NAND? Si no, ¿qué par de compuertas aprendieron?
4. **Conectividad.** Con las cuatro figuras del laboratorio 8, explica por qué s(AA) + s(BB) = s(AB) + s(BA) para cualquier perceptrón cuyas ventanas sean de 3 × 3. ¿Qué tendría que ver una ventana para romper la igualdad? Compruébalo con `figuras_minsky_papert` y `parches` de `desde_cero.py`.
5. **El invierno.** Minsky y Papert no demostraron que las redes multicapa fueran inútiles. Argumenta en un párrafo por qué el libro tuvo de todos modos ese efecto, y qué hizo falta en 1986 para revertirlo.
6. **Las tres capas.** Con la sección «Datos, cómputo y algoritmos», elige un año entre 1990 y 2010 y explica cuál de las tres capas era el cuello de botella para entrenar una red como AlexNet.
