import numpy as np
import matplotlib.pyplot as plt
import os
import json
import random
import shutil
import argparse
import sys

parser = argparse.ArgumentParser()
parser.add_argument('--class_cnt')
parser.add_argument('--file_cnt')

args = parser.parse_args()

def split_array(input_array, split_sizes):
    result = []
    index = 0
    
    for size in split_sizes:
        sub_array = input_array[index:index + size]
        result.append(sub_array)
        index += size
    
    return result

def main(argv, argc) :
    class_cnt_list = [3904, 3805, 1720, 4275, 2796, 1866, 1858, 3027, 3255, 2679, 3142]
    
    new_data_cnt_list = [54, 65, 44]

    json_file_list = os.listdir('./labels')
    json_file_list.sort()
    json_file_list = split_array(json_file_list, class_cnt_list)

    json_file_list.sort()

    idx_list = []
    for i in range(int(argc.class_cnt)) :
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
  
        idx_list[i] = random.sample(list(set(range(0, class_cnt_list[i]))-set(num_list)), int(argc.file_cnt)-len(num_list)-new_data_cnt_list[i]) 
        idx_list[i] = idx_list[i] + num_list
        idx_list[i].sort()

    for i in range(len(idx_list)) :
        cnt = 0
        for idx in idx_list[i] :
            cnt += 1
            file_name = json_file_list[i][idx]
            json_file = './labels/' + file_name
            img_file = './images/' + file_name[:-4] + 'jpg'
            #shutil.copy(json_file, '../../../../datasets/data_0905/jsons/valid/')
            #shutil.copy(img_file, '../../../../datasets/data_0905/images/valid/')
            os.system('cp ' + json_file +' ../../datasets/data_0905/jsons/valid/')
            os.system('cp ' + img_file +' ../../datasets/data_0905/images/valid/')
            #print("copy", file_name)
        #print("copy class", (i+1))
        print("copied ", cnt)
if __name__ == '__main__' :
    argv = sys.argv
    main(argv, args)
