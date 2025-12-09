# json 파일에서 class 정보와 bbox 정보를 토대로 yolov5의 label 데이터 생성

import numpy as np
import matplotlib.pyplot as plt
import os
import json
import sys
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--folder_name')

args = parser.parse_args()

def main(argv, argc) :
    json_file_list = os.listdir('./jsons/'+argc.folder_name)
    json_file_list.sort()
    cnt = 1

    for json_file_path in json_file_list :
        lines = []
        txt_file_path = f'./labels/{argc.folder_name}/{json_file_path[:-4]}txt'
        with open (f'./jsons/{argc.folder_name}/{json_file_path}', "r") as json_file :
            info = json.load(json_file)
        c = str(int(json_file_path[2]) - 1)
        w = info["images"][0]["width"]
        h = info["images"][0]["height"]
        for i in info["annotations"] : 
            box = i["bbox"]
            if box is None :
                continue 
            box_center_x = (box[0][0] + (box[1][0]-box[0][0])/2) / w
            box_center_y = (box[0][1] + (box[1][1]-box[0][1])/2) / h
            box_w = (box[1][0]-box[0][0]) / w
            box_h = (box[1][1]-box[0][1]) / h
            text_list = list(map(str , [c, box_center_x, box_center_y, box_w, box_h]))
            line = ' '.join(text_list) + '\n'
            lines.append(line)
        with open (txt_file_path, 'w') as txt_file :
            txt_file.writelines(lines)
            print(cnt, ": ", txt_file_path, "-", lines)
        cnt += 1

if __name__ == '__main__' :
    argv = sys.argv
    main(argv, args)
