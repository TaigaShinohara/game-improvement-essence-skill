import random
import sys

def run(winds, play):
    score = 0
    bells = 2
    for n, wind in enumerate(winds):
        print(f'{n+1}島　風{wind}　鐘残り{bells}　雨{score}')
        act = play('s 帆 / b 鐘 > ')
        if act == 'b':
            delta = 4 if bells else 2
            bells = max(0,bells-1)
        else:
            delta = 3 if wind == '東' else 2
        score += delta
        print(f'雨 +{delta}')
    print('豊作' if score >= 14 else 'もう少し', score)
    return score

if __name__ == '__main__':
    r = random.Random(int(sys.argv[1]) if sys.argv[1:] else None)
    run(r.sample(list('東東東西西西'),6),input)
