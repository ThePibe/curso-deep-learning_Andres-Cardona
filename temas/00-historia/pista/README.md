# Pista de arquitectura del tema 0: el perceptrón

Cada paso vive en `paso_NN.py`: enunciado con la fórmula, firma de la función, restricciones, tres ejemplos (el primero explicado), tres pistas y tres casos de prueba. Los pasos tienen dificultad fácil (F), media (M) o difícil (D).

| Paso | Archivo | Dificultad | Laboratorio del simulador |
| --- | --- | --- | --- |
| 1. Neurona de McCulloch y Pitts | `paso_01.py` | F | 1 |
| 2. Suma ponderada y escalón | `paso_02.py` | F | 3 y 4 |
| 3. Regla del perceptrón | `paso_03.py` | M | 5 |
| 4. XOR con dos capas a mano | `paso_04.py` | M | 7 |

**Cierre (ensamblar y entrenar):** con el paso 3, el perceptrón entrena en AND y en OR y falla en XOR. Se comprueba con `entrenar_perceptron` de `../desde_cero.py` o en el laboratorio 5.

Para resolver un paso, escribe la función en lugar del `raise NotImplementedError` y ejecútalo:

```sh
python paso_01.py
```

`pytest` comprueba los casos de cada paso contra la referencia de `desde_cero.py` y, si la función ya está escrita, también contra tu solución. `_comun.py` solo contiene la utilidad que imprime los resultados.
