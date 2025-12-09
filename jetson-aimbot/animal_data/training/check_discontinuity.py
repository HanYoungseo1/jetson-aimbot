import numpy as np
import matplotlib.pyplot as plt
import os
import json
import random

def split_array(input_array, split_sizes):
    result = []
    index = 0

    for size in split_sizes:
        sub_array = input_array[index:index + size]
        result.append(sub_array)
        index += size

    return result

class_cnt_list = [31074, 30700, 13743, 34152, 22258, 14960, 14857, 24154, 25974, 21587, 25255]

json_file_list = os.listdir('./labels')
json_file_list.sort()
json_file_list = split_array(json_file_list, class_cnt_list)

json_file_list.sort()

cnt_list = []

tmp_GPS = '0'
tmp_date_created = '0'

for idx in range(len(class_cnt_list)) :
    cnt_list.append(0)
    for file_name in json_file_list[idx] :
        with open ('./labels/'+file_name, "r") as json_file :
            info = json.load(json_file)
        if not((tmp_GPS == info["images"][0]["GPS"]) and (tmp_date_created == info["images"][0]["date_created"][:10])) :
            cnt_list[idx] += 1
        tmp_GPS = info["images"][0]["GPS"]
        tmp_date_created = info["images"][0]["date_created"][:10]
        
for idx in range(len(cnt_list)) :
    print("class", idx, ":", cnt_list[idx])
