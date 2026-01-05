from math import radians, sin, cos, tan

Angulo = float(input('Digite o angulo que voçe deseja:'))
Seno = sin(radians(Angulo))
print('O angulo de {} tem o SENO de {:.2f}'.format(Angulo, Seno))
Cosseno = cos(radians(Angulo))
print('O angulo de {} tem o Cosseno de {:.2f}'.format(Angulo, Cosseno))
Tangente = tan(radians(Angulo))
print('O angulo de {} tem a tangemte de {:.2f}'.format(Angulo, Tangente))