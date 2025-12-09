import numpy as np
import matplotlib.pyplot as plt
import os
import json

json_file_list = os.listdir('./labels')

tmp_GPS = '0'
tmp_date_created = '0'

json_file_list.sort()

with open ('./labels/'+json_file_list[0], "r") as json_file :
    info = json.load(json_file)
    
print(json.dumps(info, ensure_ascii=False, indent=3))
