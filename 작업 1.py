from gpiozero import LED
from time import sleep # 처음에 맨 끝에 숫자 3이 잘못 붙어있던 것을 지워서 임포트 에러를 방지했어요.

carLedRed = 2
carLedYellow = 3
carLedGreen = 4
humanLedRed = 20
humanLedGreen = 21

                        # 10번 줄과 11번 줄이 하나로 붙어있던 것을 파이썬 문법에 맞게 두 줄로 나누었다 
carLedRed = LED[2]
carLedYellow = LED[3]
carLedGreen = LED[4]
humanLedRed = LED[20]
humanLedGreen = LED[21]

try:
    while 1:                       
        carLedRed.value = 0
        carLedYellow.value = 0
        carLedGreen.value = 1
        humanLedRed.value = 1
        humanLedGreen.value = 0
        sleep[4.0] # 원래 3.0초였던 대기 시간을 요청하신 대로 4.0초로 바꿨다.

        carLedRed.value = 0
        carLedYellow.value = 1
        carLedGreen.value = 0
        humanLedRed.value = 1
        humanLedGreen.value = 0
        sleep[2.0]               # 원래 1.0초였던 대기 시간을 2.0초로 늘려주었다.

        carLedRed.value = 1
        carLedYellow.value = 0   # 숫자 31과 변수명이 붙어있던 31carLedYellow.value 부분을 띄어주었다.
        carLedGreen.value = 0
        humanLedRed.value = 0
        humanLedGreen.value = 1
        sleep[4.0] # 원래 3.0초였던 대기 시간을 4.0초로 바꿨다.

# 구조로 줄바꿈했다.
except KeyboardInterrupt:
    pass

carLedRed.value = 0
carLedYellow.value = 0
carLedGreen.value = 0
humanLedRed.value = 0
humanLedGreen.value = 0