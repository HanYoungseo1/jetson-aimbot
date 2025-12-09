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

class_cnt_list = []

all_file_list = os.listdir('./labels')
all_file_list.sort()
all_file_list = list(filter(lambda x: int(x[1:3]) < 4, all_file_list))
all_file_list.sort()
train_file_list = os.listdir('../../datasets/data_0905/jsons/train')
train_file_list.sort()

file_list = list(set(all_file_list)-set(train_file_list))
file_list.sort()
cnt = 0
tmp = 'A01'
for file_name in file_list :
    if tmp == file_name[:3]:
        cnt += 1
    else :
        class_cnt_list.append(cnt)
        cnt = 1
        tmp = file_name[:3]
class_cnt_list.append(cnt)

print(class_cnt_list)

file_list = split_array(file_list, class_cnt_list)

copy_file_list = []

for i in range(len(class_cnt_list)) :
    copy_idx_list = []
    copy_file_list.append([])
    if len(file_list[i]) < 2000 :
        copy_file_list[i] = file_list[i]
    else :
        copy_idx_list = random.sample(range(0, class_cnt_list[i]), 2000)
        copy_idx_list.sort()
        for idx in copy_idx_list :
            copy_file_list[i].append(file_list[i][idx])
cnt = 0
for file_list in copy_file_list :
    for file_name in file_list :
        json_file = './labels/' + file_name
        img_file = './images/' + file_name[:-4] +'jpg'
        os.system(f'cp {json_file} ../../datasets/data_0905/jsons/test')
        os.system(f'cp {img_file} ../../datasets/data_0905/images/test/')
        print("copy", file_name)
    print("copy class", (cnt))
    cnt += 1
