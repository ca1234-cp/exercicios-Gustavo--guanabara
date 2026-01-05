import math
co = float(input('Comprimemtovdo cateto oposto :'))

ca = float(input('Comprimento do cateto adjacente ?:'))
hi = math.hypot(co, ca)
print('A hipoternusa vai medir {:.2f}'.format(hi))

