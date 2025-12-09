import Jetson.GPIO as GPIO
import time

# 서보모터의 GPIO 핀 번호 설정
laser_pin = 40
servo_x_pin = 18  # x축 서보모터
servo_y_pin = 15  # y축 서보모터

# GPIO 모드 설정
#GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(laser_pin, GPIO.OUT)
GPIO.setup(servo_x_pin, GPIO.OUT)
GPIO.setup(servo_y_pin, GPIO.OUT)

# PWM 초기화 (주파수 50Hz로 설정)
pwm_x = GPIO.PWM(servo_x_pin, 50)
pwm_y = GPIO.PWM(servo_y_pin, 50)

# 서보모터 시작
pwm_x.start(0)  # 0% duty cycle (서보모터는 대기 상태)
pwm_y.start(0)  # 0% duty cycle (서보모터는 대기 상태)


# 서보모터 각도 설정 함수 (각도 -> duty cycle로 변환)
def set_servo_angle(servo_pwm, angle):
    #duty = 5*(angle/180) + 5  # 각도에 맞는 duty cycle 계산
    duty = angle
    servo_pwm.ChangeDutyCycle(duty)
    time.sleep(0.25)  # 서보모터가 움직일 시간을 줌

try :
    while True :
        x = float(input("x(angle):"))
        y = float(input("y(angle):"))
        x /= 10
        y /= 10
        set_servo_angle(pwm_y, y)
        set_servo_angle(pwm_x, x)



except KeyboardInterrupt:
    pass

finally:
    GPIO.cleanup()  # GPIO 설정 초기화



