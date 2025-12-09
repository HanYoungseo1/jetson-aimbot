#import firebase_admin
#from firebase_admin import credentials
#from firebase_admin import db
from datetime import datetime

import os
import json
import base64
import cv2
import numpy as np
import time

import Jetson.GPIO as GPIO
import time

# 서보모터의 GPIO 핀 번호 설정
servo_x_pin = 18  # x축 서보모터
servo_y_pin = 15  # y축 서보모터

laser_pin = 40

# GPIO 모드 설정
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BOARD)
GPIO.setup(servo_x_pin, GPIO.OUT)
GPIO.setup(servo_y_pin, GPIO.OUT)
GPIO.setup(laser_pin, GPIO.OUT, initial=GPIO.LOW)

# PWM 초기화 (주파수 50Hz로 설정)
pwm_x = GPIO.PWM(servo_x_pin, 50)
pwm_y = GPIO.PWM(servo_y_pin, 50)

pwm_x.start(5.2)  # 0% duty cycle (서보모터는 대기 상태)
pwm_y.start(5.2)  # 0% duty cycle (서보모터는 대기 상태)

x_duties = [5.6, 6.0, 6.4, 6.8, 7.2, 7.6, 8.0, 8.3, 8.7, 9.1, 9.5]
y_duties = [5.8, 6.1, 6.5, 6.9, 7.3, 7.7, 8.1]

def init_moter() :
    pwm_x.ChangeDutyCycle(5.2)  
    time.sleep(0.25)
    pwm_y.ChangeDutyCycle(5.2)
    time.sleep(0.25)

def get_duty(arr, value) :
    return min(arr, key=lambda x: abs(x - value))

def control_moter(x, y) :
    x = get_duty(x_duties, x)
    y = get_duty(y_duties, y)
    print(x)
    print(y)
    pwm_x.ChangeDutyCycle(x)
    time.sleep(0.25)
    pwm_y.ChangeDutyCycle(y)
    time.sleep(0.25)

def on_laser(delay):
    GPIO.output(laser_pin, GPIO.HIGH)
    time.sleep(delay)
    GPIO.output(laser_pin, GPIO.LOW)

# firebase 서버 연결
#cred = credentials.Certificate("animal-detect-f68f4-firebase-adminsdk-lb70u-17d2a7baf2.json")
#firebase_admin.initialize_app(cred, {'databaseURL': 'https://animal-detect-f68f4-default-rtdb.asia-southeast1.firebasedatabase.app/'})

# 파이프 경로 설정
pipe_path = "../my_pipe"

x_left = 9.5
x_right = 5.6
y_top = 5.8 
y_bottom = 8.1


# 파이프에서 데이터 읽기
try:
    while True :
        with open(pipe_path, 'r') as pipe:
            json_data = pipe.read()
            received_data = json.loads(json_data)
            print("Data received from pipe.")

        now = datetime.now()
        curr_datetime = now.strftime('%Y-%m-%d %H:%M:%S')

        received_data["time"] = curr_datetime

            # firebase 서버에 업로드
        #ref = db.reference('detected_animal')
        #new_ref = ref.push()
        #new_ref.set(received_data)
        #print(curr_datetime+ ": received to server!")

        info_len = len(received_data["info"])
        curr_idx = 1
        for info in received_data["info"] :
            x = 1 - info["xywh"][0]
            y = info["xywh"][1]
            w = info["xywh"][2]
            if x>1 and x<0 and y>1 and y<0:
                continue;
            x_aim = x_right + x*(x_left - x_right)
            y_aim = y_top + y*(y_bottom - y_top)
            delay = 0.5 if curr_idx < info_len else 5

            if w > 0.8 :
                y_aim += 0.4 
                print("near object")

            init_moter()
            control_moter(x_aim, y_aim)
            on_laser(delay)
            curr_idx += 1
        
except KeyboardInterrupt:
    pass

finally:
    GPIO.cleanup()  # GPIO 설정 초기화
