# Tema 0: Historia de la IA y del deep learning

**Módulo:** Historia · **Semana:** 0 · **Estado:** 🚧 Simulador listo (faltan notebook y reto de depuración)

[Abrir el simulador](https://thepibe.github.io/curso-deep-learning_Andres-Cardona/temas/00-historia/)

La neurona de McCulloch y Pitts, el perceptrón, los inviernos de la IA, la retropropagación, LeNet, ImageNet y AlexNet, los Transformers y los modelos fundacionales.

## Simulador

Línea de tiempo en dos carriles desde 1943 hasta hoy (2026): arriba las redes neuronales y abajo el resto de la IA (Turing, Dartmouth, los sistemas expertos, Deep Blue y AlphaGo), con sus inviernos, que no coinciden. Cada hito de las redes abre uno de nueve laboratorios: la neurona biológica (potencial de membrana, umbral y disparo todo o nada), la neurona de McCulloch y Pitts, el aprendizaje de Hebb (y la regla de Oja), la anatomía de una neurona artificial (caso clínico paso a paso, normalización, activaciones y su derivada, un paso de gradiente con entropía cruzada y la salida de dos entradas como plano 2D o como superficie 3D), las compuertas AND, OR, NAND, NOT y XOR con la prueba de que XOR no es separable, el perceptrón de Rosenblatt (narración de cada ejemplo, registro de actualizaciones, «Tu turno» y la cota de Novikoff), ADALINE con su superficie de error (en mapa 2D o como cuenco 3D), «Promesa y realidad» (paridad, conectividad de Minsky y Papert, qué faltaba y el diagrama de causas de 1969 a 1986) y XOR con dos capas, primero a mano, luego entrenado con retropropagación y por último con dos ReLU que pliegan el plano, junto a XOR levantado a 3D con la característica x₁·x₂. Las vistas 3D usan Three.js, se cargan solo al acercarse a la pantalla y tienen siempre su alternativa 2D. Cada laboratorio cierra con una pregunta de verificación para la clase. Al final hay una autoevaluación de diez preguntas con retroalimentación inmediata, y el botón «Presentar» pasa a un modo de clase: pantalla completa, letra grande y flechas para avanzar por secciones.

La línea sigue con LeNet (1989–1998, con enlace a la red viva del tema 5), ImageNet, AlexNet, el Transformer y los modelos fundacionales, y una sección de datos, cómputo y algoritmos con un control de año.

## Desde cero

Potencial de membrana de la neurona biológica, neurona de McCulloch y Pitts, neurona artificial por etapas con seis activaciones y sus derivadas, entropía cruzada y su gradiente, perceptrón de Rosenblatt con registro de actualizaciones, margen máximo y cota de Novikoff, error cuadrático de ADALINE, paridad, las figuras de conectividad de Minsky y Papert, XOR con dos capas armado a mano, XOR con dos ReLU que pliegan el plano y XOR levantado a 3D con x₁·x₂.

## Práctica en TensorTonic

—

## Piezas del tema

- [x] Simulador (`index.html`)
- [ ] Notebook PyTorch (`notebook.ipynb`)
- [x] Desde cero (`desde_cero.py`), con pruebas en `tests/test_historia.py`
- [x] Pista de arquitectura (`pista/`)
- [x] Ejercicios (`ejercicios.md`)
- [ ] Reto de depuración (`reto_depuracion.ipynb`)
- [x] Preguntas de entrevista (`preguntas.md`)

## Referencias

Trabajos originales de cada hito, en orden cronológico. El simulador enlaza cada uno en su hito y en su laboratorio.

- McCulloch, W. S. y Pitts, W. (1943). A logical calculus of the ideas immanent in nervous activity. *Bulletin of Mathematical Biophysics*, 5(4), 115–133. [DOI 10.1007/BF02478259](https://doi.org/10.1007/BF02478259)
- **Libro.** Hebb, D. O. (1949). The Organization of Behavior: A Neuropsychological Theory. Nueva York: Wiley. Enlace a la reedición de Psychology Press (2005). [DOI 10.4324/9781410612403](https://doi.org/10.4324/9781410612403)
- Turing, A. M. (1950). Computing machinery and intelligence. *Mind*, LIX(236), 433–460. [DOI 10.1093/mind/LIX.236.433](https://doi.org/10.1093/mind/LIX.236.433)
- Hodgkin, A. L. y Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology*, 117(4), 500–544. [DOI 10.1113/jphysiol.1952.sp004764](https://doi.org/10.1113/jphysiol.1952.sp004764)
- **Propuesta.** McCarthy, J., Minsky, M. L., Rochester, N. y Shannon, C. E. (1955). A proposal for the Dartmouth summer research project on artificial intelligence. Propuesta mecanografiada, 31 de agosto de 1955. Sin enlace verificado.
- Rosenblatt, F. (1958). The perceptron: A probabilistic model for information storage and organization in the brain. *Psychological Review*, 65(6), 386–408. [DOI 10.1037/h0042519](https://doi.org/10.1037/h0042519)
- Widrow, B. y Hoff, M. E. (1960). Adaptive switching circuits. *1960 IRE WESCON Convention Record*, parte 4, 96–104. Enlace a la versión de informe técnico en DTIC. [DOI 10.21236/ad0241531](https://doi.org/10.21236/ad0241531)
- Novikoff, A. B. J. (1962). On convergence proofs on perceptrons. *Proceedings of the Symposium on the Mathematical Theory of Automata*, Polytechnic Institute of Brooklyn. Sin enlace verificado.
- Moore, G. E. (1965). Cramming more components onto integrated circuits. *Electronics*, 38(8). Enlace a la reimpresión en *Proceedings of the IEEE*, 86(1), 82–85 (1998). [DOI 10.1109/JPROC.1998.658762](https://doi.org/10.1109/jproc.1998.658762)
- **Libro.** Minsky, M. y Papert, S. (1969). Perceptrons: An Introduction to Computational Geometry. Cambridge, MA: MIT Press. Enlace a la reedición de 2017. [DOI 10.7551/mitpress/11301.001.0001](https://doi.org/10.7551/mitpress/11301.001.0001)
- **Informe.** Lighthill, J. (1973). Artificial Intelligence: A General Survey. En *Artificial Intelligence: a paper symposium*. Londres: Science Research Council. Sin enlace verificado.
- **Tesis.** Werbos, P. J. (1974). Beyond Regression: New Tools for Prediction and Analysis in the Behavioral Sciences. Tesis doctoral, Harvard University. Sin enlace verificado.
- Oja, E. (1982). Simplified neuron model as a principal component analyzer. *Journal of Mathematical Biology*, 15(3), 267–273. [DOI 10.1007/BF00275687](https://doi.org/10.1007/BF00275687)
- Hopfield, J. J. (1982). Neural networks and physical systems with emergent collective computational abilities. *Proceedings of the National Academy of Sciences*, 79(8), 2554–2558. [DOI 10.1073/pnas.79.8.2554](https://doi.org/10.1073/pnas.79.8.2554)
- McDermott, J. (1982). R1: A rule-based configurer of computer systems. *Artificial Intelligence*, 19(1), 39–88. [DOI 10.1016/0004-3702(82)90021-2](https://doi.org/10.1016/0004-3702%2882%2990021-2)
- Rumelhart, D. E., Hinton, G. E. y Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature*, 323(6088), 533–536. [DOI 10.1038/323533a0](https://doi.org/10.1038/323533a0)
- LeCun, Y., Boser, B., Denker, J. S. et al. (1989). Backpropagation applied to handwritten zip code recognition. *Neural Computation*, 1(4), 541–551. [DOI 10.1162/neco.1989.1.4.541](https://doi.org/10.1162/neco.1989.1.4.541)
- Cybenko, G. (1989). Approximation by superpositions of a sigmoidal function. *Mathematics of Control, Signals, and Systems*, 2(4), 303–314. [DOI 10.1007/BF02551274](https://doi.org/10.1007/BF02551274)
- Hochreiter, S. y Schmidhuber, J. (1997). Long short-term memory. *Neural Computation*, 9(8), 1735–1780. [DOI 10.1162/neco.1997.9.8.1735](https://doi.org/10.1162/neco.1997.9.8.1735)
- LeCun, Y., Bottou, L., Bengio, Y. y Haffner, P. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE*, 86(11), 2278–2324. [DOI 10.1109/5.726791](https://doi.org/10.1109/5.726791)
- Campbell, M., Hoane, A. J. y Hsu, F.-h. (2002). Deep Blue. *Artificial Intelligence*, 134(1–2), 57–83. [DOI 10.1016/S0004-3702(01)00129-1](https://doi.org/10.1016/S0004-3702%2801%2900129-1)
- Hinton, G. E., Osindero, S. y Teh, Y.-W. (2006). A fast learning algorithm for deep belief nets. *Neural Computation*, 18(7), 1527–1554. [DOI 10.1162/neco.2006.18.7.1527](https://doi.org/10.1162/neco.2006.18.7.1527)
- Deng, J., Dong, W., Socher, R. et al. (2009). ImageNet: A large-scale hierarchical image database. *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 248–255. [DOI 10.1109/CVPR.2009.5206848](https://doi.org/10.1109/CVPR.2009.5206848)
- Nair, V. y Hinton, G. E. (2010). Rectified linear units improve restricted Boltzmann machines. *Proceedings of the 27th International Conference on Machine Learning (ICML)*. [página de G. Hinton, Universidad de Toronto](https://www.cs.toronto.edu/~hinton/absps/reluICML.pdf)
- Krizhevsky, A., Sutskever, I. y Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems (NeurIPS)*, 25. [actas de NeurIPS](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html)
- Maas, A. L., Hannun, A. Y. y Ng, A. Y. (2013). Rectifier nonlinearities improve neural network acoustic models. *Proceedings of the 30th International Conference on Machine Learning (ICML)*. [página de A. Maas, Universidad de Stanford](https://ai.stanford.edu/~amaas/papers/relu_hybrid_icml2013_final.pdf)
- Srivastava, N., Hinton, G., Krizhevsky, A., Sutskever, I. y Salakhutdinov, R. (2014). Dropout: A simple way to prevent neural networks from overfitting. *Journal of Machine Learning Research*, 15. [JMLR](https://www.jmlr.org/papers/v15/srivastava14a.html)
- Goodfellow, I. J., Pouget-Abadie, J., Mirza, M. et al. (2014). Generative adversarial nets. *Advances in Neural Information Processing Systems (NeurIPS)*, 27. [actas de NeurIPS](https://papers.nips.cc/paper_files/paper/2014/hash/f033ed80deb0234979a61f95710dbe25-Abstract.html)
- Kingma, D. P. y Ba, J. (2014). Adam: A method for stochastic optimization. *International Conference on Learning Representations (ICLR)*, 2015. [arXiv:1412.6980](https://arxiv.org/abs/1412.6980)
- Bahdanau, D., Cho, K. y Bengio, Y. (2014). Neural machine translation by jointly learning to align and translate. *International Conference on Learning Representations (ICLR)*, 2015. [arXiv:1409.0473](https://arxiv.org/abs/1409.0473)
- Ioffe, S. y Szegedy, C. (2015). Batch normalization: Accelerating deep network training by reducing internal covariate shift. *Proceedings of the 32nd International Conference on Machine Learning (ICML)*, PMLR 37, 448–456. [PMLR](https://proceedings.mlr.press/v37/ioffe15.html)
- Russakovsky, O., Deng, J., Su, H. et al. (2015). ImageNet large scale visual recognition challenge. *International Journal of Computer Vision*, 115, 211–252. [DOI 10.1007/s11263-015-0816-y](https://doi.org/10.1007/s11263-015-0816-y)
- He, K., Zhang, X., Ren, S. y Sun, J. (2016). Deep residual learning for image recognition. *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 770–778. [DOI 10.1109/CVPR.2016.90](https://doi.org/10.1109/CVPR.2016.90)
- Hendrycks, D. y Gimpel, K. (2016). Gaussian error linear units (GELUs). Preprint de arXiv. [arXiv:1606.08415](https://arxiv.org/abs/1606.08415)
- Silver, D., Huang, A., Maddison, C. J. et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature*, 529(7587), 484–489. [DOI 10.1038/nature16961](https://doi.org/10.1038/nature16961)
- Jouppi, N. P., Young, C., Patil, N. et al. (2017). In-datacenter performance analysis of a tensor processing unit. *Proceedings of the 44th Annual International Symposium on Computer Architecture (ISCA)*, 1–12. [DOI 10.1145/3079856.3080246](https://doi.org/10.1145/3079856.3080246)
- Vaswani, A., Shazeer, N., Parmar, N. et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems (NeurIPS)*, 30. [actas de NeurIPS](https://papers.nips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html)
- Devlin, J., Chang, M.-W., Lee, K. y Toutanova, K. (2019). BERT: Pre-training of deep bidirectional transformers for language understanding. *Proceedings of NAACL-HLT 2019*, 4171–4186. [DOI 10.18653/v1/N19-1423](https://doi.org/10.18653/v1/N19-1423)
- Kaplan, J., McCandlish, S., Henighan, T. et al. (2020). Scaling laws for neural language models. Preprint de arXiv. [arXiv:2001.08361](https://arxiv.org/abs/2001.08361)
- Brown, T. B., Mann, B., Ryder, N. et al. (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems (NeurIPS)*, 33. [actas de NeurIPS](https://papers.nips.cc/paper_files/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html)
- Ho, J., Jain, A. y Abbeel, P. (2020). Denoising diffusion probabilistic models. *Advances in Neural Information Processing Systems (NeurIPS)*, 33. [actas de NeurIPS](https://papers.nips.cc/paper_files/paper/2020/hash/4c5bcfec8584af0d967f1ab10179ca4b-Abstract.html)
- Dosovitskiy, A., Beyer, L., Kolesnikov, A. et al. (2020). An image is worth 16x16 words: Transformers for image recognition at scale. Preprint de arXiv. [arXiv:2010.11929](https://arxiv.org/abs/2010.11929)
- Bommasani, R., Hudson, D. A., Adeli, E. et al. (2021). On the opportunities and risks of foundation models. Preprint de arXiv (Center for Research on Foundation Models, Stanford). [arXiv:2108.07258](https://arxiv.org/abs/2108.07258)
- Ouyang, L., Wu, J., Jiang, X. et al. (2022). Training language models to follow instructions with human feedback. Preprint de arXiv. [arXiv:2203.02155](https://arxiv.org/abs/2203.02155)
- **Anuncio.** OpenAI (2022). Introducing ChatGPT. Anuncio en el sitio oficial de OpenAI, 30 de noviembre de 2022. [openai.com](https://openai.com/index/chatgpt/)
