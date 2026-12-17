# Tema 5: Redes convolucionales

**Módulo:** Visión · **Semana:** 5 · **Estado:** ✅ Listo

Tensores, convolución con stride, padding y dilatación, canales y parámetros, activaciones, pooling, campo receptivo, softmax, retropropagación y entrenamiento.

[Abrir el simulador](https://thepibe.github.io/curso-deep-learning_Andres-Cardona/temas/05-cnn/)

## Simulador

Simulador de CNN completo (publicado): red viva que se dibuja, convolución paso a paso, calculadora de parámetros, campo receptivo con LeNet-5 y VGG-16, retropropagación numérica y entrenamiento en vivo.

**Vista 3D.** En «Canales, filtros y parámetros», el volumen de la convolución sigue a la calculadora. Se ve la entrada H × W × Cᵢₙ (por defecto, la imagen RGB de 8 × 8 de «La imagen es un tensor», con sus canales R, G y B), un filtro K × K × Cᵢₙ que atraviesa todos los canales y la pila de Cₒᵤₜ mapas de salida, con la casilla que produce el filtro. Hay tres capas de ejemplo: la imagen RGB, la primera capa de AlexNet y una capa intermedia de VGG. La vista 2D alternativa pone los canales uno al lado del otro. El campo receptivo se queda en 2D.

**CNN de extremo a extremo.** Laboratorio con una red completa para dígitos de 28 × 28, escrita en JavaScript sin librerías: Conv 3×3 (4) + ReLU → max-pool → Conv 3×3 (8) + ReLU → max-pool → flatten → densa 32 + ReLU → densa 10 + softmax, con 7 098 parámetros. Los datos son 500 dígitos sintéticos generados en el navegador (400 de entrenamiento y 100 de prueba) y también se puede dibujar a mano. La vista general muestra la forma de cada tensor y los parámetros de cada capa; el detalle de cada una enseña la operación con números reales: el kernel que recorre la imagen con stride y padding elegibles, qué valor gana en la ReLU y en cada ventana de pooling, los pesos de las densas coloreados por signo y magnitud, y softmax con la entropía cruzada. Se entrena con SGD o Adam (Paso, Época, Entrenar) y se ven las curvas, la matriz de confusión, el gradiente de cada kernel y la historia animada de los filtros de la primera capa. Incluye un recorrido guiado de 10 pasos, cinco preguntas tipo entrevista y una prueba numérica de los gradientes. `tests/test_cnn_extremo.py` ejecuta el mismo núcleo con Node: comprueba los gradientes con diferencias finitas y que la red pase del 90 % de exactitud en prueba en menos de un minuto.

## Desde cero

Conv2d con im2col, max-pooling y sus gradientes.

## Casos aplicados

| | Caso |
| --- | --- |
| Salud | Tejido en histopatología (PathMNIST); lesiones de piel (ISIC). |
| Industria | Defectos en superficies de acero (NEU) y en piezas fabricadas (MVTec AD). |

## Práctica en TensorTonic

Pista AlexNet; «Multichannel 2D Convolution».

## Piezas del tema

- [x] Simulador (`index.html`)
- [ ] Notebook PyTorch (`notebook.ipynb`)
- [ ] Desde cero (`desde_cero.py`)
- [ ] Pista de arquitectura (`pista/`)
- [ ] Ejercicios (`ejercicios.md`)
- [ ] Reto de depuración (`reto_depuracion.ipynb`)
- [ ] Preguntas de entrevista (`preguntas.md`)

## Referencias

Trabajos originales de cada sección, en orden cronológico. El simulador enlaza cada uno junto a la fórmula o la sección que sale de él.

- Rumelhart, D. E., Hinton, G. E. y Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature*, 323(6088), 533–536. [DOI 10.1038/323533a0](https://doi.org/10.1038/323533a0)
- LeCun, Y., Boser, B., Denker, J. S. et al. (1989). Backpropagation applied to handwritten zip code recognition. *Neural Computation*, 1(4), 541–551. [DOI 10.1162/neco.1989.1.4.541](https://doi.org/10.1162/neco.1989.1.4.541)
- LeCun, Y., Bottou, L., Bengio, Y. y Haffner, P. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE*, 86(11), 2278–2324. [DOI 10.1109/5.726791](https://doi.org/10.1109/5.726791)
- Nair, V. y Hinton, G. E. (2010). Rectified linear units improve restricted Boltzmann machines. *Proceedings of the 27th International Conference on Machine Learning (ICML)*. [página de G. Hinton, Universidad de Toronto](https://www.cs.toronto.edu/~hinton/absps/reluICML.pdf)
- Krizhevsky, A., Sutskever, I. y Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems (NeurIPS)*, 25. [actas de NeurIPS](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html)
- Maas, A. L., Hannun, A. Y. y Ng, A. Y. (2013). Rectifier nonlinearities improve neural network acoustic models. *Proceedings of the 30th International Conference on Machine Learning (ICML)*. [página de A. Maas, Universidad de Stanford](https://ai.stanford.edu/~amaas/papers/relu_hybrid_icml2013_final.pdf)
- Sutskever, I., Martens, J., Dahl, G. y Hinton, G. (2013). On the importance of initialization and momentum in deep learning. *Proceedings of the 30th International Conference on Machine Learning (ICML)*, PMLR 28, 1139–1147. [PMLR](https://proceedings.mlr.press/v28/sutskever13.html)
- Lin, M., Chen, Q. y Yan, S. (2013). Network in network. *International Conference on Learning Representations (ICLR)*, 2014. [arXiv:1312.4400](https://arxiv.org/abs/1312.4400)
- Yosinski, J., Clune, J., Bengio, Y. y Lipson, H. (2014). How transferable are features in deep neural networks?. *Advances in Neural Information Processing Systems (NeurIPS)*, 27. [actas de NeurIPS](https://papers.nips.cc/paper_files/paper/2014/hash/532a2f85b6977104bc93f8580abbb330-Abstract.html)
- Srivastava, N., Hinton, G., Krizhevsky, A., Sutskever, I. y Salakhutdinov, R. (2014). Dropout: A simple way to prevent neural networks from overfitting. *Journal of Machine Learning Research*, 15. [JMLR](https://www.jmlr.org/papers/v15/srivastava14a.html)
- Kingma, D. P. y Ba, J. (2014). Adam: A method for stochastic optimization. *International Conference on Learning Representations (ICLR)*, 2015. [arXiv:1412.6980](https://arxiv.org/abs/1412.6980)
- Simonyan, K. y Zisserman, A. (2014). Very deep convolutional networks for large-scale image recognition. Preprint de arXiv. [arXiv:1409.1556](https://arxiv.org/abs/1409.1556)
- Ioffe, S. y Szegedy, C. (2015). Batch normalization: Accelerating deep network training by reducing internal covariate shift. *Proceedings of the 32nd International Conference on Machine Learning (ICML)*, PMLR 37, 448–456. [PMLR](https://proceedings.mlr.press/v37/ioffe15.html)
- He, K., Zhang, X., Ren, S. y Sun, J. (2015). Delving deep into rectifiers: Surpassing human-level performance on ImageNet classification. *IEEE International Conference on Computer Vision (ICCV)*, 1026–1034. [DOI 10.1109/ICCV.2015.123](https://doi.org/10.1109/ICCV.2015.123)
- Yu, F. y Koltun, V. (2015). Multi-scale context aggregation by dilated convolutions. *International Conference on Learning Representations (ICLR)*, 2016. [arXiv:1511.07122](https://arxiv.org/abs/1511.07122)
- He, K., Zhang, X., Ren, S. y Sun, J. (2016). Deep residual learning for image recognition. *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 770–778. [DOI 10.1109/CVPR.2016.90](https://doi.org/10.1109/CVPR.2016.90)
- Luo, W., Li, Y., Urtasun, R. y Zemel, R. (2016). Understanding the effective receptive field in deep convolutional neural networks. *Advances in Neural Information Processing Systems (NeurIPS)*, 29. [actas de NeurIPS](https://papers.nips.cc/paper_files/paper/2016/hash/c8067ad1937f728f51288b3eb986afaa-Abstract.html)
- Dumoulin, V. y Visin, F. (2016). A guide to convolution arithmetic for deep learning. Preprint de arXiv. [arXiv:1603.07285](https://arxiv.org/abs/1603.07285)
- Hendrycks, D. y Gimpel, K. (2016). Gaussian error linear units (GELUs). Preprint de arXiv. [arXiv:1606.08415](https://arxiv.org/abs/1606.08415)
- Selvaraju, R. R., Cogswell, M., Das, A. et al. (2017). Grad-CAM: Visual explanations from deep networks via gradient-based localization. *IEEE International Conference on Computer Vision (ICCV)*, 618–626. [DOI 10.1109/ICCV.2017.74](https://doi.org/10.1109/iccv.2017.74)
- Howard, A. G., Zhu, M., Chen, B. et al. (2017). MobileNets: Efficient convolutional neural networks for mobile vision applications. Preprint de arXiv. [arXiv:1704.04861](https://arxiv.org/abs/1704.04861)
- Ilse, M., Tomczak, J. M. y Welling, M. (2018). Attention-based deep multiple instance learning. *Proceedings of the 35th International Conference on Machine Learning (ICML)*, PMLR 80, 2127–2136. [PMLR](https://proceedings.mlr.press/v80/ilse18a.html)
