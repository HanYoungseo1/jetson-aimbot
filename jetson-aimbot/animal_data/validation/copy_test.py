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
    print(argc.class_cnt)
    print(argc.file_cnt)
    json_file_list = os.listdir('./labels')
    json_file_list.sort()
    json_file_list = split_array(json_file_list, class_cnt_list)

    json_file_list.sort()

    idx_list = []


if __name__ == '__main__' :
    argv = sys.argv
    main(argv, args)
