[![Open in MATLAB Online](https://www.mathworks.com/images/responsive/global/open-in-matlab-online.svg)](https://matlab.mathworks.com/open/github/v1?repo=EmmanuelCID/MSFPF)

# Proyecto final — Aterosclerosis periférica multisegmentaria con calcificación arterial

Repositorio académico de la asignatura **Modelado de Sistemas Fisiológicos**, del programa de **Ingeniería Biomédica** del Tecnológico Nacional de México / Instituto Tecnológico de Tijuana. El proyecto se desarrolla sobre el **sistema cardiovascular** y documenta los productos solicitados en la **sección 6.11: Repositorio de GitHub** del instructivo de la asignatura.

Se formuló una representación electrohidráulica de **tercer orden** para comparar el comportamiento de un segmento arterial de referencia (**control**) con una condición simulada de **aterosclerosis periférica multisegmentaria con calcificación arterial** (**caso**). La respuesta distal se estudia mediante un circuito de parámetros concentrados con resistencias, capacitancias e inductancia. Se calcula la función de transferencia, el error en estado estacionario y la estabilidad, y se comparan las respuestas en lazo abierto con la respuesta obtenida al incorporar un **controlador PID**. El desarrollo utiliza MATLAB, Simulink, Simscape Electrical y Python.

**Integrantes del equipo:**

| Integrante | Número de control | Correo institucional |
|---|---|---|
| Cid Pacheco Emmanuel | 23212187 | l23212187@tectijuana.edu.mx |
| Macias Armenta Diego | 23212212 | l23212212@tectijuana.edu.mx |
| Munguia Silva Yesenia Isamar | 23212217 | l23212217@tectijuana.edu.mx |

**Docente:** Dr. Paul Antonio Valle Trujillo — paul.valle@tectijuana.edu.mx  
**Asignatura:** Modelado de Sistemas Fisiológicos  
**Programa:** Ingeniería Biomédica  
**Departamento:** Ingeniería Eléctrica y Electrónica  
**Institución:** Tecnológico Nacional de México / Instituto Tecnológico de Tijuana  
**Bitácora del proyecto:** 19 de noviembre de 2026

---

<a id="contenido"></a>
## Contenido

1. [Resumen](#resumen)
2. [Competencia y objetivos](#objetivos)
3. [Relación con el temario y alcance](#temario)
4. [Sistema cardiovascular y enfermedad seleccionada](#fisiologia)
5. [Analogía eléctrica y circuito equivalente](#analogia)
6. [Parámetros del control y del caso](#parametros)
7. [Formulación mediante ecuaciones integro-diferenciales](#ecuaciones)
8. [Función de transferencia](#transferencia)
9. [Error en estado estacionario](#error)
10. [Estabilidad y polos](#estabilidad)
11. [Entrada y condiciones de simulación](#entrada)
12. [Implementación en Simulink y Simscape](#simulink)
13. [Ejecución y figuras de MATLAB](#matlab)
14. [Diseño y sintonización PID](#pid)
15. [Interpretación de los resultados](#resultados)
16. [Reproducción en Python y verificación cruzada](#python)
17. [Diagrama fisiológico en BioRender](#biorender)
18. [Discusión, limitaciones y conclusiones](#discusion)
19. [Secuencia de trabajo](#flujo)
20. [Materiales del repositorio](#archivos)
21. [Requisitos y reproducibilidad](#reproducibilidad)
22. [Declaración de uso de modelos de lenguaje](#llm)
23. [Referencias](#referencias)

---

<a id="resumen"></a>
## 1. Resumen

El sistema cardiovascular distribuye la sangre a los tejidos a través de una red de vasos impulsada por los gradientes de presión generados por el corazón. La **aterosclerosis** puede producir estrechamientos (estenosis) que elevan la resistencia al flujo; cuando existe **calcificación arterial**, la disminución de la distensibilidad de la pared modifica la respuesta pulsátil. El calificativo *multisegmentaria* se utiliza aquí para describir la presencia de lesiones en más de un tramo de la circulación periférica.

El proyecto representa estas alteraciones mediante un **circuito RLC de parámetros concentrados**. Las resistencias equivalen a la oposición al flujo, las capacitancias a la complianza de las arterias y la inductancia a la inertancia sanguínea. El modelo recibe una señal pulsátil de entrada, $P_{ao}(t)$, y entrega como salida el voltaje del nodo distal, $P_A(t)$, que se interpreta de forma normalizada como presión arterial periférica.

Se comparan un escenario de referencia y un caso alterado mediante la modificación **heurística** de $R_0$, $R_{est}$, $L$, $C_{prox}$ y $C_{dist}$, mientras que $R_{out}$ permanece constante. Con las funciones de transferencia de tercer orden se analiza la atenuación de la respuesta distal, la estabilidad y el error ante un escalón unitario auxiliar. Finalmente, se sintoniza un PID para que la salida del caso se aproxime a la respuesta del control. Los archivos suministrados incluyen el circuito de Simscape, las funciones de transferencia, la representación por ecuaciones, el cuaderno de MATLAB, el programa en Python y sus figuras.

**Alcance:** los parámetros eléctricos son didácticos; las señales se expresan en voltios dentro de la analogía y **no constituyen mediciones de presión clínica en mmHg ni un modelo validado para diagnóstico o tratamiento**.

**Palabras clave:** sistema cardiovascular; aterosclerosis periférica; circuito RLC; modelo matemático; controlador PID; simulaciones numéricas.

[Volver al contenido](#contenido)

---

<a id="objetivos"></a>
## 2. Competencia y objetivos

### Competencia a desarrollar

Modelizar un proceso fisiológico mediante una analogía eléctrica, desarrollar ecuaciones dinámicas y funciones de transferencia, analizar la estabilidad y el error estacionario, e implementar estrategias de control clásico mediante simulación y comparación de resultados computacionales.

### Objetivo general

**Analizar mediante un circuito eléctrico de tercer orden el efecto de la aterosclerosis periférica multisegmentaria con calcificación arterial sobre la respuesta de presión distal y evaluar, en simulación, la capacidad de un controlador PID para reducir la diferencia entre el modelo de caso y el de control.**

### Objetivos específicos

- Identificar los procesos de resistencia, almacenamiento e inercia que intervienen en la circulación arterial.
- Establecer las correspondencias entre el sistema fisiológico y los componentes $R_0$, $R_{est}$, $L$, $C_{prox}$, $C_{dist}$ y $R_{out}$.
- Definir los parámetros de los escenarios control y caso y construir sus circuitos equivalentes.
- Formular el sistema de ecuaciones integro-diferenciales y calcular las funciones de transferencia.
- Determinar el error de seguimiento ante un escalón unitario y la estabilidad mediante los polos.
- Aplicar una entrada pulsátil para comparar las respuestas en lazo abierto.
- Incorporar y sintonizar un controlador PID para el escenario de caso.
- Comparar las respuestas registradas en MATLAB/Simulink con las producidas mediante Python.
- Documentar resultados, código, diagramas, modelos y referencias en GitHub.

[Volver al contenido](#contenido)

---

<a id="temario"></a>
## 3. Relación con el temario y alcance

| Área | Contenidos aplicados |
|---|---|
| Fisiología cardiovascular | Presión, flujo arterial, estenosis y distensibilidad vascular |
| Modelado matemático | Analogía electrohidráulica, leyes de Kirchhoff, ecuaciones integro-diferenciales y función de transferencia de tercer orden |
| Ingeniería de control | Lazo abierto/cerrado, polos, estabilidad, error estacionario y PID |
| Experimentación *in silico* | Simulink, Simscape Electrical, cuaderno MATLAB, Python y comparación de curvas |
| Documentación técnica | Bitácora, diagramas, resultados, README y citación del repositorio |

La simulación aborda una **representación fenomenológica de la circulación periférica**, no un modelo anatómico individualizado del sistema arterial completo. No se han utilizado mediciones de pacientes para ajustar los componentes.

[Volver al contenido](#contenido)

---

<a id="fisiologia"></a>
## 4. Sistema cardiovascular y enfermedad seleccionada

La circulación arterial depende del bombeo cardíaco, de la oposición vascular al flujo y de la capacidad de las paredes arteriales para expandirse y recuperar su forma. En el proyecto, el segmento proximal representa el trayecto anterior a la lesión; la rama distal representa el lecho vascular posterior a la estenosis.

La **aterosclerosis periférica multisegmentaria** se relaciona con la presencia de placas en distintos segmentos arteriales que reducen la luz disponible para el paso de sangre. La **calcificación** se representa mediante una pared menos distensible. Las modificaciones se modelan de manera heurística a través del incremento de resistencias y la disminución de capacitancias. Se comparan dos escenarios:

- **Control (individuo sano):** resistencias menores y mayor complianza arterial equivalente.
- **Caso (alteración patológica simulada):** mayor resistencia proximal y por estenosis, menor complianza proximal y distal, y mayor inertancia asignada al circuito.

La variable de salida $P_A(t)$ corresponde al **voltaje del nodo distal**; fisiológicamente se interpreta como una señal análoga a la presión distal, pero no representa una lectura clínica calibrada.

[Volver al contenido](#contenido)

---

<a id="analogia"></a>
## 5. Analogía eléctrica y circuito equivalente

El circuito propuesto combina una rama principal de transporte con dos elementos capacitivos a tierra y una resistencia periférica de salida. La entrada $P_{ao}(t)$ se aplica mediante una fuente de voltaje; el nodo de salida $P_A(t)$ se mide respecto a la referencia eléctrica.

| Elemento | Función eléctrica | Interpretación fisiológica dentro de la analogía |
|---|---|---|
| $P_{ao}(t)$ | Fuente de voltaje | Presión aórtica o arterial proximal que impulsa el flujo |
| $R_0$ | Resistor en serie | Resistencia arterial proximal |
| $C_{prox}$ | Capacitor a tierra | Complianza de la pared arterial proximal |
| $R_{est}$ | Resistor en serie | Resistencia adicional asociada con la estenosis |
| $L$ | Inductor en serie | Inertancia de la sangre y oposición a variaciones rápidas del flujo |
| $C_{dist}$ | Capacitor a tierra | Complianza arterial distal |
| $R_{out}$ | Resistencia a tierra | Resistencia de la red vascular periférica |
| $P_A(t)$ | Voltaje del nodo distal | Señal de presión distal equivalente (salida) |

### Circuito construido en Simscape Electrical

<p align="center">
  <img src="Circuito_equivalente.png" alt="Circuito eléctrico RLC de tercer orden construido en Simscape Electrical" width="850">
</p>

El circuito contiene $R_0$ en serie con la fuente. Después de $R_0$ se conecta $C_{prox}$ hacia tierra; enseguida se encuentran $R_{est}$ y $L$ en serie, y en el nodo final se conectan $C_{dist}$ y $R_{out}$ en paralelo. La salida se mide en ese último nodo.

**Fuente del esquema:** recorte del circuito mostrado en la [bitácora del proyecto](Proyecto_Bitacora.pdf), página 1. También se conserva el modelo editable [sistema.slx](sistema.slx).

[Volver al contenido](#contenido)

---

<a id="parametros"></a>
## 6. Parámetros del control y del caso

Los valores fueron **seleccionados heurísticamente** por el equipo para observar diferencias cualitativas entre ambos escenarios, según se declara en la bitácora.

| Parámetro | Control | Caso | Cambio planteado |
|---|---:|---:|---|
| $R_0$ | 0.5 Ω | 1 Ω | Incremento de la resistencia proximal |
| $R_{est}$ | 0.5 Ω | 5 Ω | Incremento de la oposición por estenosis |
| $L$ | 0.02 H | 0.04 H | Aumento de la inertancia equivalente |
| $C_{prox}$ | 0.10 F | 0.05 F | Disminución de la complianza proximal |
| $C_{dist}$ | 0.20 F | 0.06 F | Disminución de la complianza distal |
| $R_{out}$ | 2 Ω | 2 Ω | Se mantiene constante |

El incremento de $R_{est}$ representa la mayor oposición al flujo a través de una lesión estenótica. La reducción de $C_{prox}$ y $C_{dist}$ aproxima la pérdida de distensibilidad arterial asociada a la calcificación. El incremento de $L$ es una **elección del modelo**, no una medida directa de aumento de masa sanguínea por la patología.

Las unidades indicadas son las de los componentes eléctricos y **no equivalen directamente** a unidades fisiológicas de resistencia, compliancia o inertancia vascular.

[Volver al contenido](#contenido)

---

<a id="ecuaciones"></a>
## 7. Formulación mediante ecuaciones integro-diferenciales

Se definen las variables internas:

- $P_1(t)$: voltaje del nodo posterior a $R_0$.
- $I_0(t)$: corriente que atraviesa $R_0$.
- $I_L(t)$: corriente de la rama en serie $R_{est}$–$L$.
- $P_A(t)$: voltaje de salida medido en el nodo distal.

A partir de las leyes de Kirchhoff y las relaciones constitutivas de los componentes:

$$
P_{ao}(t)=R_0 I_0(t)+P_1(t),
$$

$$
I_0(t)=C_{prox}\frac{dP_1(t)}{dt}+I_L(t),
$$

$$
P_1(t)=R_{est}I_L(t)+L\frac{dI_L(t)}{dt}+P_A(t),
$$

$$
I_L(t)=C_{dist}\frac{dP_A(t)}{dt}+\frac{P_A(t)}{R_{out}}.
$$

Despejando las derivadas y expresando el modelo en forma integral:

$$
\boxed{
P_1(t)=P_1(0)+\frac{1}{C_{prox}}\int_0^t
\left[\frac{P_{ao}(\tau)-P_1(\tau)}{R_0}-I_L(\tau)\right]d\tau
}
$$

$$
\boxed{
I_L(t)=I_L(0)+\frac{1}{L}\int_0^t
\left[P_1(\tau)-P_A(\tau)-R_{est}I_L(\tau)\right]d\tau
}
$$

$$
\boxed{
P_A(t)=P_A(0)+\frac{1}{C_{dist}}\int_0^t
\left[I_L(\tau)-\frac{P_A(\tau)}{R_{out}}\right]d\tau
}
$$

Los tres elementos de almacenamiento independientes, $C_{prox}$, $L$ y $C_{dist}$, dan lugar a un sistema de **tercer orden**. Estas expresiones constituyen la base para la representación mediante integradores en Simulink. El desarrollo manuscrito puede consultarse en [Analisis_matematico.pdf](Analisis_matematico.pdf).

[Volver al contenido](#contenido)

---

<a id="transferencia"></a>
## 8. Función de transferencia

Considerando **condiciones iniciales nulas**, se aplica la transformada de Laplace a las ecuaciones del circuito. La función de transferencia de la planta es:

$$
\boxed{G(s)=\frac{P_A(s)}{P_{ao}(s)}
=\frac{1}{a_3s^3+a_2s^2+a_1s+a_0}}
$$

Los coeficientes están definidos por:

$$
\begin{aligned}
a_3 &=R_0C_{prox}LC_{dist},\\[3pt]
a_2 &=LC_{dist}+R_0C_{prox}\left(R_{est}C_{dist}+\frac{L}{R_{out}}\right),\\[3pt]
a_1 &=R_{est}C_{dist}+\frac{L}{R_{out}}+R_0C_{prox}\left(1+\frac{R_{est}}{R_{out}}\right)+R_0C_{dist},\\[3pt]
a_0 &=1+\frac{R_{est}+R_0}{R_{out}}.
\end{aligned}
$$

### Funciones de transferencia por condición

**Control:**

$$
\boxed{G_{control}(s)=\frac{1}{0.0002s^3+0.0095s^2+0.2725s+1.5}}
$$

**Caso:**

$$
\boxed{G_{caso}(s)=\frac{1}{0.00012s^3+0.0184s^2+0.555s+4}}
$$

Estas expresiones coinciden con los coeficientes utilizados en los bloques `Transfer Fcn` del archivo de Simulink y con los calculados en [Python.py](Python.py).

[Volver al contenido](#contenido)

---

<a id="error"></a>
## 9. Error en estado estacionario

El error en estado estacionario se calcula **ante un escalón unitario auxiliar**, para distinguir la ganancia estática de la respuesta a los pulsos periódicos utilizados posteriormente. Para el error entre entrada y salida de la planta en lazo abierto:

$$
e(t)=P_{ao}(t)-P_A(t),\qquad P_{ao}(s)=\frac{1}{s}.
$$

El teorema del valor final permite determinar:

$$
P_A(\infty)=G(0)=\frac{1}{a_0},\qquad
\boxed{e_{ss}=1-G(0)}.
$$

| Condición | Ganancia estática $G(0)$ | Salida final al escalón unitario | Error $e_{ss}$ |
|---|---:|---:|---:|
| Control | $1/1.5=0.6667$ | 0.6667 | 0.3333 (33.33 %) |
| Caso | $1/4=0.2500$ | 0.2500 | 0.7500 (75.00 %) |

La menor ganancia estática del caso es consistente con una señal distal más atenuada. Estos errores **no corresponden al error del controlador PID** ni describen un valor final constante de la entrada pulsátil.

[Volver al contenido](#contenido)

---

<a id="estabilidad"></a>
## 10. Estabilidad y polos

La estabilidad de las plantas se analiza a partir de las raíces de sus respectivos denominadores.

| Condición | Polos aproximados $s_i$ | Interpretación |
|---|---|---|
| Control | $-6.9374$, $-20.2813\pm25.8799j$ | Estable; contiene un par complejo conjugado con parte real negativa |
| Caso | $-115.9139$, $-26.6143$, $-10.8051$ | Estable; tres polos reales negativos |

Los polos de ambos modelos tienen parte real estrictamente negativa y, por tanto, **las dos plantas son estables en lazo abierto**. La condición de control incorpora modos transitorios asociados con un par de polos complejos; el caso presenta tres polos reales negativos. La comparación ilustra cómo la modificación simultánea de resistencias, capacitancias e inductancia altera la dinámica de la respuesta.

Los valores se obtuvieron de los coeficientes documentados en el [análisis matemático](Analisis_matematico.pdf) y están calculados mediante `numpy.roots` en [Python.py](Python.py).

[Volver al contenido](#contenido)

---

<a id="entrada"></a>
## 11. Entrada y condiciones de simulación

Se utiliza un **tren de pulsos rectangulares** para representar esquemáticamente una excitación arterial periódica. No es un impulso ideal de Dirac, aunque el cuaderno MATLAB conserva en un encabezado la expresión «Respuesta al impulso unitario».

$$
P_{ao}(t)=\begin{cases}
100,&0\leq (t\bmod 1\,\mathrm{s})<0.3\,\mathrm{s},\
0,&\text{en el resto de cada período}.
\end{cases}
$$

| Parámetro | Valor |
|---|---:|
| Amplitud eléctrica | 100 V |
| Período de los pulsos | 1 s |
| Duración de cada pulso | 0.3 s |
| Ciclo de trabajo | 30 % |
| Frecuencia | 1 Hz |
| Duración de la gráfica MATLAB | 10 s |
| Duración de la gráfica Python | 5 s |
| Solver MATLAB/Simulink indicado en cuaderno | `ode15s` |
| Paso máximo indicado en cuaderno | `1e-3` s |
| Resolución temporal del programa Python | `1e-3` s |

La elección de 100 V es una **normalización eléctrica didáctica**: no debe identificarse automáticamente con una presión fisiológica de 100 mmHg. La frecuencia de 1 Hz corresponde a 60 ciclos por minuto en la escala temporal escogida para la simulación.

[Volver al contenido](#contenido)

---

<a id="simulink"></a>
## 12. Implementación en Simulink y Simscape Electrical

El archivo [sistema.slx](sistema.slx) contiene dos subsistemas principales: **Control** y **Caso**. Las representaciones utilizadas incluyen:

| Implementación | Contenido | Objetivo |
|---|---|---|
| Circuito equivalente (CE) | Resistencias, capacitores, inductancia, fuentes y sensor de voltaje de Simscape Electrical | Representar la analogía electrohidráulica |
| Función de transferencia (FT) | Bloques `Transfer Fcn` con coeficientes de cada condición | Reproducir la respuesta entrada–salida |
| Ecuaciones integro-diferenciales (EID) | Subsistemas construidos mediante ganancias, sumas e integradores | Modelar la dinámica a partir de ecuaciones de estado |
| Control PID | Bloque `PID Controller` aplicado al escenario de caso | Evaluar seguimiento de la respuesta del control |

En el nivel superior se utiliza `Pulse Generator` (100 V, 1 s y 30 %), así como bloques `To Workspace` para registrar las señales `F`, `Fsx`, `Fsy`, `PID`, `CE` y `EID`. El modelo entregado también contiene salidas individuales para las distintas representaciones. La figura principal de MATLAB se genera con `F`, `Fsx`, `Fsy` y `PID`.

[Volver al contenido](#contenido)

---

<a id="matlab"></a>
## 13. Ejecución y figuras de MATLAB

El cuaderno [Cuadernillo.mlx](Cuadernillo.mlx), acompañado de su versión [Cuadernillo.pdf](Cuadernillo.pdf), registra la ejecución del modelo en Simulink y la generación de la gráfica.

### Configuración utilizada

```matlab
clc; clear; close all; warning('off','all')
file = 'sistema';
open_system(file)

parameters.StopTime = '10';
parameters.Solver = 'ode15s';
parameters.MaxStep = '1e-3';

x = sim(file,parameters);
plotsignals(x.tout,x.F,x.Fsx,x.Fsy,x.PID)
```

La función de graficación representa cuatro señales: entrada $P_{ao}(t)$, salida del control $P_A(t)$, salida del caso $P_A(t)$ y salida del caso con PID. La gráfica resultante se proporciona como [Proyecto_matlab.png](Proyecto_matlab.png).

<p align="center">
  <img src="Proyecto_matlab.png" alt="Respuestas de MATLAB: entrada, control, caso y salida del caso con PID" width="900">
</p>

[Volver al contenido](#contenido)

---

<a id="pid"></a>
## 14. Diseño y sintonización del controlador PID

La estrategia de control utiliza la respuesta del escenario sano como **referencia** para el escenario patológico simulado. En consecuencia, el error de seguimiento se define como:

$$
\boxed{e(t)=P_{A,control}(t)-P_{A,PID}(t)}.
$$

Se emplea un controlador PID continuo con derivada filtrada:

$$
K(s)=k_P+\frac{k_I}{s}+\frac{k_D N s}{s+N}.
$$

La relación de lazo cerrado entre la referencia y la salida del caso se expresa como:

$$
T(s)=\frac{K(s)G_{caso}(s)}{1+K(s)G_{caso}(s)},
$$

y la salida controlada respecto a la entrada original es:

$$
P_{A,PID}(s)=T(s)G_{control}(s)P_{ao}(s).
$$

### Ganancias registradas

Los valores de la captura de `PID Tuner` coinciden, hasta los decimales mostrados, con los parámetros guardados en el archivo de Simulink y los redondeados en Python.

| Parámetro | Valor utilizado |
|---|---:|
| Ganancia proporcional $k_P$ | 1044.2355 |
| Ganancia integral $k_I$ | 4195.5891 |
| Ganancia derivativa $k_D$ | 57.7464 |
| Coeficiente de filtro $N$ | 78707.1609 |

<p align="center">
  <img src="Controlador.png" alt="PID Tuner: parámetros y respuesta al escalón de referencia" width="850">
</p>

### Indicadores de PID Tuner

| Indicador | Valor mostrado |
|---|---:|
| Tiempo de subida | 0.00162 s |
| Tiempo de establecimiento | 0.0559 s |
| Sobreimpulso | 73.8 % |
| Valor pico (referencia unitaria) | 1.74 |
| Margen de ganancia | 26.9 dB, aproximadamente a $3.26\times10^3$ rad/s |
| Margen de fase | 10.7°, aproximadamente a 689 rad/s |

**Interpretación:** la respuesta del sintonizador es rápida, pero muestra **un sobreimpulso elevado (73.8 %) y margen de fase reducido**. El resultado demuestra el ajuste utilizado en el proyecto, no un desempeño necesariamente óptimo o robusto. Estos indicadores corresponden al ensayo de seguimiento al escalón del sintonizador y **no deben confundirse** con las amplitudes de los pulsos de 100 V de las gráficas completas.

[Volver al contenido](#contenido)

---

<a id="resultados"></a>
## 15. Interpretación de los resultados

La figura de MATLAB permite comparar las respuestas durante diez ciclos. La entrada aparece como una serie de pulsos rectangulares de 100 V. La salida del control aumenta hasta picos visualmente cercanos a **56–57 V**, mientras que el caso sin controlador presenta picos cercanos a **23–24 V**. Son aproximaciones leídas de la figura, no mediciones clínicas ni valores exportados de las señales originales.

El comportamiento observado es coherente con la diferencia entre las plantas: en el caso, el aumento de $R_0$ y $R_{est}$ y la reducción de $C_{prox}$ y $C_{dist}$ modifican la amplitud y la forma de la señal distal. La curva de la condición alterada es menor que la del control a lo largo de los pulsos representados.

Después de incorporar el PID, la respuesta controlada mostrada en la gráfica queda **muy próxima a la curva del control**. La mejora se observa en el seguimiento de la amplitud y el comportamiento temporal en la figura presentada. No obstante, la captura por sí sola no permite cuantificar integralmente el error ni evaluar restricciones fisiológicas reales de una intervención.

### Diferencias fundamentales

| Aspecto | Control | Caso sin PID | Caso con PID |
|---|---|---|---|
| Condición | Referencia sana del modelo | Aterosclerosis y calcificación simuladas | Caso con retroalimentación matemática |
| Parámetros de planta | Valores de referencia | Resistencias mayores y complianzas menores | Misma planta de caso; se incorpora controlador |
| Respuesta a los pulsos | Picos mayores | Picos notablemente atenuados | Sigue de cerca la referencia de control en la figura |
| Interpretación | Respuesta deseada del modelo | Alteración hemodinámica simulada | Corrección matemática *in silico*, no tratamiento validado |

[Volver al contenido](#contenido)

---

<a id="python"></a>
## 16. Reproducción en Python y verificación cruzada

El programa [Python.py](Python.py) reproduce las plantas con `python-control`, `numpy` y `matplotlib`. Define la misma señal pulsátil y construye el PID con el mismo conjunto de ganancias, aplicando retroalimentación negativa al modelo de caso.

### Fragmento del cálculo de las plantas

```python
def sistema(R0, Rest, L, Cprox, Cdist, Rout):
    a3 = R0*Cprox*L*Cdist
    a2 = L*Cdist + R0*Cprox*(Rest*Cdist + L/Rout)
    a1 = Rest*Cdist + L/Rout + R0*Cprox*(1 + Rest/Rout) + R0*Cdist
    a0 = 1 + (Rest + R0)/Rout
    return ctrl.tf([1], [a3, a2, a1, a0])
```

[Ver gráfica de Python: entrada, control, caso y respuesta con PID](Proyecto_python.pdf)

### Comparación entre herramientas

| Verificación | Evidencia disponible | Observación |
|---|---|---|
| Funciones de transferencia | Análisis matemático, Simulink y Python | Coinciden en los coeficientes documentados |
| Polos | Análisis manuscrito y `numpy.roots` | Son coherentes con las plantas construidas |
| Entrada | `Pulse Generator` y vector `F` en Python | Coinciden en amplitud, período y duración |
| Respuesta en lazo abierto | Gráficas de MATLAB y Python | Coincidencia cualitativa de forma y niveles en los primeros cinco segundos |
| Seguimiento con PID | Simulink, sintonizador y Python | Curvas controladas próximas a la referencia en las figuras |
| EID frente a FT y CE | Subsistemas presentes en `sistema.slx` | La superposición cuantitativa completa no queda demostrada con las figuras principales suministradas |

**Alcance de la verificación:** MATLAB grafica 10 s y Python grafica 5 s. Para una comparación numérica punto a punto, ejecutar ambas plataformas con exactamente el mismo horizonte temporal y guardar los datos de salida, no solamente las imágenes. Tampoco debe confundirse la similitud visual con una verificación cuantitativa de error.

[Volver al contenido](#contenido)

---

<a id="biorender"></a>
## 17. Diagrama fisiológico en BioRender

La ilustración desarrollada en BioRender relaciona la anatomía cardiovascular con el circuito de parámetros concentrados e identifica el segmento arterial proximal, las estenosis, el almacenamiento elástico de las paredes y la red distal. Distingue visualmente una arteria sana de una arteria con placa aterosclerótica y señala la entrada $P_{ao}(t)$ y la salida $P_A(t)$.

<p align="center">
  <img src="BioRender.png" alt="Esquema fisiológico de aterosclerosis periférica y su analogía con el circuito eléctrico RLC" width="900">
</p>

**Archivo original:** [BioRender.png](BioRender.png).

La figura es una representación conceptual: las posiciones anatómicas y los componentes del circuito no deben interpretarse como una reconstrucción de un paciente ni como un mapeo uno a uno de cada arteria real.

[Volver al contenido](#contenido)

---

<a id="discusion"></a>
## 18. Discusión, limitaciones y conclusiones

### Discusión

El uso de resistencias, capacitancias e inductancia proporciona un esquema matemático comprensible para estudiar la transmisión y atenuación de una señal pulsátil. El incremento de resistencia asociado con las estenosis y la reducción de complianza asociada con la calcificación generan una salida distal claramente menor en el escenario patológico simulado. Los polos muestran que las dos plantas consideradas son estables en lazo abierto, aunque su dinámica y ganancia estática son diferentes.

El PID disminuye visualmente la diferencia entre la salida del caso y la del control en la gráfica periódica. No obstante, el sintonizador revela un sobreimpulso importante; por ello, un posible trabajo posterior sería estudiar una configuración menos agresiva que busque un mejor compromiso entre seguimiento, sobreimpulso y robustez.

### Interpretación fisiológica del control

En términos conceptuales, la salida del PID representa una **acción correctora abstracta** sobre la señal de entrada al modelo alterado. Podría utilizarse como punto de partida para discutir intervenciones capaces de modificar la perfusión distal, pero **no es una dosificación, una modificación física demostrada de la placa, ni un protocolo de tratamiento**. La presión distal real está sujeta a mecanismos de autorregulación, anatomía vascular, propiedades no lineales y restricciones clínicas que aquí no se modelan.

### Limitaciones

- El circuito es un modelo de parámetros concentrados (0D), que no resuelve la propagación espacial ni las reflexiones de ondas en un árbol arterial real.
- Los componentes son lineales e invariantes en el tiempo; en vasos reales, resistencia y complianza varían con condiciones fisiológicas y enfermedad.
- La selección de parámetros es heurística, no ajustada a datos hemodinámicos de pacientes.
- La amplitud de 100 V y las escalas temporales corresponden a la simulación eléctrica; no existe aquí una calibración directa a mmHg.
- El modelo no permite localizar ni cuantificar anatómicamente lesiones individuales o calcificaciones a partir de la salida simulada.
- Las figuras muestran una validación visual; no se adjuntan tablas de error temporal ni una validación experimental o clínica.

### Conclusiones

El proyecto permitió construir un modelo de tercer orden para estudiar cualitativamente el efecto de una enfermedad arterial periférica sobre una señal de presión distal equivalente. A partir de un circuito eléctrico se formularon ecuaciones dinámicas, se obtuvieron las funciones de transferencia y se comprobó que las plantas de referencia y caso son estables en lazo abierto. El análisis de estado estacionario muestra una ganancia menor y un error mayor en el caso simulado.

Las simulaciones de MATLAB y Python muestran una atenuación marcada de la salida del caso y un seguimiento cercano a la referencia después de incorporar el PID. El modelo cumple una finalidad de **aprendizaje de modelado y control fisiológico**; cualquier aplicación biomédica real requeriría calibración, validación y un análisis de seguridad mucho más amplio.

[Volver al contenido](#contenido)

---

<a id="flujo"></a>
## 19. Secuencia de trabajo

```mermaid
flowchart TD
    A[Sistema cardiovascular y patología] --> B[Analogía electrohidráulica]
    B --> C[Selección heurística de parámetros]
    C --> D[Circuitos de control y caso]
    D --> E[Ecuaciones integro-diferenciales]
    E --> F[Funciones de transferencia]
    F --> G[Error estacionario, polos y estabilidad]
    D --> H[Simulink y Simscape Electrical]
    F --> H
    H --> I[Respuestas en lazo abierto]
    I --> J[PID y lazo cerrado]
    F --> K[Python]
    J --> K
    J --> L[Cuaderno MATLAB]
    L --> M[Comparación de gráficas]
    K --> M
    A --> N[Diagrama BioRender]
    M --> O[README y documentación GitHub]
    N --> O
```

[Volver al contenido](#contenido)

---

<a id="archivos"></a>
## 20. Materiales del repositorio

| Archivo | Contenido | Uso |
|---|---|---|
| [Analisis_matematico.pdf](Analisis_matematico.pdf) | Circuito, derivación de funciones de transferencia, error, polos y ecuaciones | Desarrollo matemático |
| [Proyecto_Bitacora.pdf](Proyecto_Bitacora.pdf) | Selección de patología, parámetros y justificación de la analogía | Registro del proyecto |
| [sistema.slx](sistema.slx) | Subsistemas de control y caso, circuitos CE, FT, EID y PID | Modelo Simulink |
| [Cuadernillo.mlx](Cuadernillo.mlx) | Ejecución MATLAB y función de graficación | Cuaderno editable |
| [Cuadernillo.pdf](Cuadernillo.pdf) | Exportación del cuaderno | Consulta del procedimiento |
| [Proyecto_matlab.png](Proyecto_matlab.png) | Entrada, control, caso y tratamiento durante 10 s | Figura de MATLAB |
| [Python.py](Python.py) | Plantas de tercer orden, polos, PID y simulación | Código Python |
| [Proyecto_python.pdf](Proyecto_python.pdf) | Comparación generada por Python durante 5 s | Figura vectorial |
| [Proyecto_python.png](Proyecto_python.png) | Vista PNG de la figura de Python | Visualización en el README |
| [Controlador.png](Controlador.png) | Ganancias PID y métricas de sintonización | Evidencia del controlador |
| [BioRender.png](BioRender.png) | Representación biológica y analogía eléctrica | Diagrama fisiológico |
| [Ensayo gráfico.pdf](<Ensayo gráfico.pdf>) | Ensayo gráfico del proyecto final| Incorporado |
| [README.md](README.md) | Presentación y guía de reproducción del proyecto | Documento principal |
| [CITATION.cff](CITATION.cff) | Metadatos para citar el repositorio | Citación académica |

[Volver al contenido](#contenido)

---

<a id="reproducibilidad"></a>
## 21. Requisitos y reproducibilidad

### Herramientas necesarias

- MATLAB y Simulink para abrir el cuaderno y ejecutar el archivo `.slx`.
- Simscape Electrical para los elementos del circuito equivalente.
- Herramientas de diseño y ajuste del bloque `PID Controller` para revisar la configuración del control.
- Python 3 y bibliotecas `control`, `numpy` y `matplotlib`.
- Git y GitHub para la publicación del repositorio.

### Reproducir en MATLAB/Simulink

1. Descargar los archivos de este repositorio en una misma carpeta.
2. Abrir `sistema.slx` y verificar los parámetros de las plantas, el bloque `Pulse Generator` y las ganancias del PID.
3. Abrir `Cuadernillo.mlx` y establecer como carpeta actual la ubicación de los archivos.
4. Ejecutar el cuaderno con `file = 'sistema'`, solver `ode15s`, paso máximo `1e-3` y `StopTime = '10'`.
5. Revisar la disponibilidad de los datos `F`, `Fsx`, `Fsy` y `PID` en la salida de simulación `x`.
6. Generar la gráfica y, si se desea, corregir la etiqueta del eje de ordenadas a `$P_A(t)$`.

### Reproducir en Python

```bash
python -m pip install numpy matplotlib control
python Python.py
```

[Volver al contenido](#contenido)

---


<a id="llm"></a>
## 22. Declaración de uso de modelos de lenguaje

### Modelo de lenguaje utilizado

Se utilizó **Gemini**, modelo de lenguaje desarrollado por Google, como herramienta de apoyo durante la etapa inicial de investigación y conceptualización del proyecto final.

### Finalidad de su uso

El uso de Gemini tuvo como propósito complementar la investigación preliminar sobre el sistema cardiovascular y la aterosclerosis periférica multisegmentaria con calcificación arterial. Se empleó para facilitar la interpretación de los procesos fisiológicos mediante una analogía eléctrica, justificar las modificaciones propuestas entre los escenarios de control y caso, y analizar la selección de una señal de entrada adecuada para las simulaciones.

### Actividades realizadas con apoyo del LLM

1. **Interpretación fisiológica:** descripción general de la aterosclerosis periférica, la estenosis arterial y la pérdida de distensibilidad asociada con la calcificación vascular.

2. **Analogía electrohidráulica:** identificación de las correspondencias entre los componentes eléctricos $R_0$, $R_{est}$, $L$, $C_{prox}$, $C_{dist}$ y $R_{out}$ y las propiedades hemodinámicas del sistema cardiovascular.

3. **Justificación de los parámetros:** análisis cualitativo de las diferencias entre el individuo sano y el caso patológico, considerando el incremento de las resistencias, la reducción de las capacitancias y la modificación de la inertancia. Los valores numéricos fueron seleccionados heurísticamente por el equipo.

4. **Selección de la señal de entrada:** comparación de señales escalón, sinusoidal y pulsos rectangulares. Se seleccionó un tren de pulsos de amplitud de 100 V, duración de 0.3 s y periodo de 1 s como representación eléctrica simplificada del comportamiento pulsátil cardiovascular.

5. **Orientación bibliográfica:** identificación de fuentes académicas relacionadas con fisiología cardiovascular, modelos Windkessel y modelado de la circulación sanguínea.

### Fuentes bibliográficas sugeridas por el LLM

Como parte de la investigación preliminar se identificaron las siguientes referencias, posteriormente revisadas y utilizadas por los integrantes del equipo como sustento teórico del proyecto:

1. Guyton, A. C., y Hall, J. E. (2016). *Tratado de Fisiología Médica* (13.ª ed.). Elsevier.

2. Westerhof, N., Lankhaar, J. W., y Westerhof, B. E. (2009). *The arterial Windkessel*. *Medical & Biological Engineering & Computing, 47*(2), 131–141. https://doi.org/10.1007/s11517-008-0359-2

3. Nichols, W. W., O'Rourke, M. F., y Vlachopoulos, C. (2011). *McDonald's Blood Flow in Arteries: Theoretical, Experimental and Clinical Principles* (6.ª ed.). Hodder Arnold.

4. Shi, Y., Lawford, P., y Hose, R. (2011). *Review of Zero-D and 1-D Models of Blood Flow in the Cardiovascular System*. *BioMedical Engineering OnLine, 10*, artículo 33. https://doi.org/10.1186/1475-925X-10-33

Estas fuentes se incorporaron al apartado de referencias del proyecto para respaldar la descripción fisiológica, la interpretación del circuito y los fundamentos del modelado cardiovascular.

### Declaración de autoría y responsabilidad académica

Declaramos que **el desarrollo matemático y la programación del proyecto fueron realizados por los integrantes del equipo**. Esto comprende la aplicación de las leyes de Kirchhoff, la formulación de ecuaciones integro-diferenciales, la obtención de las funciones de transferencia, el cálculo del error en estado estacionario, el análisis de estabilidad y la determinación de los polos.

Asimismo, la construcción de los circuitos equivalentes, la implementación de los modelos en MATLAB/Simulink y Simscape Electrical, el desarrollo del código en Python y la configuración del controlador PID fueron realizados por los estudiantes.

El modelo de lenguaje Gemini se utilizó como herramienta complementaria de investigación y orientación conceptual, sin sustituir el desarrollo matemático, la programación ni la interpretación de los resultados. Los integrantes del equipo asumen la responsabilidad académica por los procedimientos, cálculos, modelos y resultados presentados.

[Volver al contenido](#contenido)


---

<a id="referencias"></a>
## 23. Referencias

Las siguientes obras figuran en la [bitácora del proyecto](Proyecto_Bitacora.pdf), página 7. Se conservan tal como fueron registradas por el equipo; su consulta y verificación bibliográfica final corresponden a los integrantes.

1. Guyton, A. C., y Hall, J. E. (2016). *Tratado de Fisiología Médica* (13.ª ed.). Elsevier.
2. Westerhof, N., Lankhaar, J. W., y Westerhof, B. E. (2009). *The arterial Windkessel*. *Medical & Biological Engineering & Computing, 47*(2), 131–141. https://doi.org/10.1007/s11517-008-0359-2
3. Nichols, W. W., O’Rourke, M. F., y Vlachopoulos, C. (2011). *McDonald’s Blood Flow in Arteries: Theoretical, Experimental and Clinical Principles* (6.ª ed.). Hodder Arnold.
4. Shi, Y., Lawford, P., y Hose, R. (2011). *Review of Zero-D and 1-D Models of Blood Flow in the Cardiovascular System*. *BioMedical Engineering OnLine, 10*, artículo 33. https://doi.org/10.1186/1475-925X-10-33
5. Valle Trujillo, P. A. (2026). *Modelado de Sistemas Fisiológicos*, capítulo 6, sección 6.11 «Repositorio de GitHub». Tecnológico Nacional de México / Instituto Tecnológico de Tijuana. Material de la asignatura.

[Volver al contenido](#contenido)

---

## Uso académico

El repositorio se presenta como evidencia del **proyecto final de Modelado de Sistemas Fisiológicos**. La analogía eléctrica, las salidas simuladas y el controlador PID son recursos de formación en modelado matemático y control; no están destinados a medir, diagnosticar, prevenir ni tratar la aterosclerosis en pacientes.
