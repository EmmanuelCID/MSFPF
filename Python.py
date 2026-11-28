"""
Proyecto final: Aterosclerosis periférica multisegmentaria con calcificación arterial

Departamento de Ingeniería Eléctrica y Electrónica, Ingeniería Biomédica
Tecnológico Nacional de México [TecNM - Tijuana]
Blvd. Alberto Limón Padilla s/n, C.P. 22454, Tijuana, B.C., México

Nombre de los alumnos: Cid Pacheco Emmanuel, Macias Armenta Diego, Yesenia Isamar Munguia Silva
Número de control: 23212187, 23212212, 23212217
Correo institucional: l23212187@tectijuana.edu.mx, l23212212@tectijuana.edu.mx, l23212217@tectijuana.edu.mx

Asignatura: Modelado de Sistemas Fisiológicos
Docente: Dr. Paul Antonio Valle Trujillo; paul.valle@tectijuana.edu.mx


"""
import control as ctrl
import numpy as np
import matplotlib.pyplot as plt

x0, t0, tend, dt, w, h = 0, 0, 5, 1E-3, 12, 7
N = round((tend - t0) / dt) + 1
t = np.linspace(t0, tend, N)


def sistema(R0, Rest, L, Cprox, Cdist, Rout):
    a3 = R0*Cprox*L*Cdist
    a2 = (L*Cdist)+R0*Cprox*(Rest*Cdist+(L/Rout))
    a1 = Rest*Cdist+(L/Rout)+R0*Cprox*(1+(Rest/Rout))+R0*Cdist
    a0 = 1+((Rest+R0)/Rout)
    num = [1]
    den = [a3, a2, a1, a0]
    sys = ctrl.tf(num, den)
    polos = np.roots(den)
    return sys, polos


R0, Rest, L, Cprox, Cdist, Rout = 0.5, 0.5, 0.02, 0.1, 0.2, 2
syscontrol, polos = sistema(R0, Rest, L, Cprox, Cdist, Rout)
print(f'Funcion de transferencia del control: {syscontrol}')
print(f'Polos del sistema: {polos}\n')


R0, Rest, L, Cprox, Cdist, Rout = 1, 5, 0.04, 0.05, 0.06, 2
syscaso, polos = sistema(R0, Rest, L, Cprox, Cdist, Rout)
print(f'Funcion de transferencia del caso: {syscaso}')
print(f'Polos del sistema: {polos}\n')


def controlador(kP, kI, kD, Nf, sys):
    numPID = [kP + kD * Nf, kP * Nf + kI, kI * Nf]
    denPID = [1, Nf, 0]
    PIDF = ctrl.tf(numPID, denPID)
    sysPID = ctrl.feedback(ctrl.series(PIDF, sys), 1, sign=-1)
    return sysPID


casoPID = controlador(1044.2355, 4195.5891, 57.7464,
                     78707.1609, syscaso)
print(f'Funcion de transferencia del caso en lazo cerrado: {casoPID}')


F = np.zeros(N)
F[np.mod(t, 1)< 0.3] = 100
_, Fsx = ctrl.forced_response(syscontrol, t, F, x0)
_, Fsy = ctrl.forced_response(syscaso, t, F, x0)
_, PID = ctrl.forced_response(casoPID, t, Fsx, x0)



clr1 = np.array([149, 100, 221]) / 255
clr2 = np.array([255, 190, 145]) / 255
clr3 = np.array([118, 196, 87]) / 255
clr4 = np.array([100, 150, 200]) / 255
clr5 = np.array([97, 45, 83]) / 255
clr6 = np.array([44, 87, 69]) / 255


plt.rcParams['font.size'] = 11
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman', 'DejaVu Serif']

fg1 = plt.figure(1, figsize=(10, 6))
plt.plot(t, F, '-', linewidth=1.5, color=clr1,
         label=r'$P_ao(t)$')
plt.plot(t, Fsx, '-', linewidth=1.5, color=clr2,
         label=r'$P_A(t)$: Control')
plt.plot(t, Fsy, '--', linewidth=1.5, color=clr3,
         label=r'$P_A(t)$: Caso')
plt.plot(t, PID, '--', linewidth=1.5, color=clr4,
         label='PID(t): Tratamiento')


plt.grid(False)
plt.xlim(0, 5)
plt.xticks(np.arange(0, 5.1, 0.5))
plt.ylim(0, 120)
plt.yticks(np.round(np.arange(0,121, 20), 1))

plt.xlabel('t [s]')
plt.ylabel(r'$P_A(t)$ [V]')

plt.legend(bbox_to_anchor=(0.5, 1.12),
           loc='center', ncol=3, frameon=False)

fg1.savefig('Proyecto.pdf', bbox_inches='tight')
plt.show()