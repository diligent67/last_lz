import math
def main():
    calc_lum = lambda s: math.sqrt(s/3.86e33) #Вводим лямбда функцию для подсчета светимости звезды
    s = float(input('Введите болометрический показатель звезды: '))
    print('Средний радиус обитаемой зоны: ', calc_lum(s))
if __name__ == "__main__": 
    main()
