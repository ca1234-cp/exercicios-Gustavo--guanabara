larguara = float(input('largura da parede:'))
altura =  float(input('Atura da parede:'))
Area = larguara * altura
print('Sua parede tem adimensão de {}x{} e sua are é de {}m2.'.format(larguara, altura, Area))
TINTA = Area / 2
print('Para pintar essa parede, voce precisará de {}l de tinta.' .format(TINTA))