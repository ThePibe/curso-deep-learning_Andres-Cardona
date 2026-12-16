# Guía de voz y estilo

Cómo se escriben los textos del curso: portada, simuladores, README, ejercicios y preguntas. Complementa [PRODUCT.md](../PRODUCT.md) y [DESIGN.md](../DESIGN.md). Si algo de aquí choca con esos dos, mandan ellos.

## Voz

- Un profesor que explica en clase con el simulador proyectado: directo, concreto, sin adornos.
- Una idea por frase, de 20 palabras o menos como regla.
- Presente y tú. Las instrucciones van en imperativo: «Mueve w₁», «Pulsa Un paso». Nunca usted.
- Se explica el porqué, no solo el qué: «El XOR no se separa con una recta porque…».

## Lo que no se escribe

- Palabras de venta: revolucionario, potente, increíble, poderoso, mágico, de vanguardia.
- Palabras que hacen sentir torpe al lector: simplemente, obviamente, fácil, basta con.
- Signos de exclamación, emojis en las páginas y rayas en la interfaz. Se usan punto, dos puntos o punto y coma. Los emojis de estado solo van en los README.
- Cifras de rendimiento o resultados que no salgan del código o de un paper citado.

## Términos técnicos

- El término en español con el inglés entre paréntesis y en cursiva la primera vez: «retropropagación (*backpropagation*)». Después, solo el español.
- Se quedan en inglés porque así se usan en el campo: deep learning, dropout, embedding, token, stride, padding, pooling, batch, transfer learning, softmax y los nombres de modelos y métodos (ResNet, Adam, LoRA).
- «deep learning» va en minúscula en la prosa. «Deep Learning» con mayúscula solo en el nombre del curso: «Curso de Deep Learning, Andrés Cardona».
- Glosario fijo. Si un concepto ya tiene nombre aquí, no se cambia por estilo:

| Concepto | Se escribe | No se escribe |
| --- | --- | --- |
| backpropagation | retropropagación | backprop, propagación hacia atrás |
| gradient descent | descenso de gradiente | descenso del gradiente |
| learning rate | tasa de aprendizaje | ritmo, velocidad de aprendizaje |
| loss function | función de pérdida | función de costo |
| epoch | época | epoch |
| overfitting | sobreajuste | sobreentrenamiento |
| hidden layer | capa oculta | capa escondida |
| weight, bias | peso, sesgo | bias |
| gate | compuerta | puerta |
| fine-tuning | ajuste fino | afinamiento |
| recall | exhaustividad | sensibilidad (salvo en el caso clínico, donde se aclara) |
| receptive field | campo receptivo | campo de recepción |

## Números y fórmulas

- Punto decimal (0.16), igual que en el código y en NumPy, para que lo que se lee coincida con lo que se calcula.
- Unidades y porcentajes con espacio: 8 GB, 25 %.
- Toda fórmula va en KaTeX y tiene al lado algo que la ejecuta. Las variables del texto se escriben igual que en la fórmula.

## Títulos y mayúsculas

- Mayúscula solo en la primera palabra y en nombres propios: «Campo receptivo de una red convolucional».
- El título de un tema dice el recorrido o la pregunta: «De la neurona de 1943 al XOR de dos capas».
- El título de un laboratorio es un sustantivo corto: «Neurona de McCulloch y Pitts».

## Cómo se escribe un laboratorio

1. **Título:** la pieza que aísla.
2. **Contexto:** una frase con el problema que resuelve esa pieza.
3. **Instrucción:** un verbo en imperativo y qué mirar: «Mueve el umbral hasta que la neurona dispare solo con las dos entradas activas».
4. **Lectura:** qué cambió y por qué, en una caja fija y visible, no en un tooltip.
5. **Pregunta de cierre:** una predicción que el estudiante comprueba moviendo un control.

## La fila de un tema en la portada

- Una frase con los conceptos del tema.
- «**En el simulador.**» y una frase en segunda persona que empieza con un verbo: «Cambias capas, neuronas y activación, y ves la frontera de decisión redibujarse en vivo».
- En los temas en construcción, esa frase describe el plan y se ajusta cuando el simulador exista.
- Estados: **Listo** (todas las piezas y las pruebas en verde), **Simulador listo** (el simulador está publicado y faltan otras piezas) y **En construcción**. Nada de «Próximamente» ni «Pendiente». `tests/test_portal.py` comprueba que la portada y el README de cada tema digan lo mismo.

## Microcopy

- Botones en infinitivo, con verbo y objeto cuando el resultado no es obvio: «Entrenar una época», «Reiniciar pesos», «Añadir conv». Un solo botón principal por laboratorio.
- Etiquetas de control con la palabra y el símbolo: «Tasa de aprendizaje (η)».
- Enlaces que se entienden solos: «Paper original de Rosenblatt (1958)», nunca «aquí».
- Texto alternativo que dice lo que muestra la figura, no «imagen de…».
- Las preguntas de cada tema se llaman «preguntas tipo entrevista».

## Citas

- En el texto: autor y año junto a la idea, con enlace al DOI, arXiv o página oficial: «(Rosenblatt, 1958)».
- En «Referencias»: autores, año, título, revista o congreso y enlace verificado.

## Revisión antes de publicar un tema

- [ ] Todas las instrucciones en tú e imperativo.
- [ ] Cada término en inglés aparece traducido la primera vez.
- [ ] Ninguna frase pasa de dos líneas en el panel de teoría.
- [ ] Ningún número sin fuente: todo sale del código o de un paper citado.
- [ ] Botones con verbo; ningún «OK», «Enviar» ni «Aquí».
- [ ] Se lee bien proyectado y a 400 px de ancho.
