import numpy as np
import matplotlib.pyplot as plt
import os
import json
import random
import shutil

def split_array(input_array, split_sizes):
    result = []
    index = 0
    
    for size in split_sizes:
        sub_array = input_array[index:index + size]
        result.append(sub_array)
        index += size
    
    return result

class_cnt_list = [31074, 30700, 13743]
new_data_cnt_list = []

for directory in os.listdir('data_0903/images') :
   new_data_cnt_list.append(len(os.listdir('data_0903/images/'+directory))) 


json_file_list = os.listdir('./labels')
json_file_list.sort()
json_file_list = split_array(json_file_list, class_cnt_list)

json_file_list.sort()

idx_list = []

for i in range(len(class_cnt_list)) :
    num_list = []
    idx_list.append([])
    tmp_GPS = '0'
    tmp_date_created = '0'
    idx = 0
    for json_file_path in json_file_list[i] :
        with open ('./labels/'+json_file_path, "r") as json_file :
            info = json.load(json_file)
        if not((tmp_GPS == info["images"][0]["GPS"]) and (tmp_date_created == info["images"][0]["date_created"][:16])) :
            num_list.append(idx)
        idx += 1
        tmp_GPS = info["images"][0]["GPS"]
        tmp_date_created = info["images"][0]["date_created"][:16]
  
    idx_list[i] = random.sample(list(set(range(0, class_cnt_list[i]))-set(num_list)), 13500-len(num_list)-new_data_cnt_list[i]) 
    idx_list[i] = idx_list[i] + num_list
    idx_list[i].sort()

for i in range(len(idx_list)) :
    for idx in idx_list[i] :
        file_name = json_file_list[i][idx]
        json_file = './labels/' + file_name
        img_file = './images/' + file_name[:-4] + 'jpg'
        shutil.copy(json_file, '../../datasets/data_0905/jsons/train/')
        shutil.copy(img_file, '../../datasets/data_0905/images/train/')
        print("copy", file_name)
    print("copy class", (i+1))
