import numpy as np
import matplotlib.pyplot as plt
import os
import json

json_file_list = os.listdir('./labels')
json_file_list.sort()

for idx in range(0,10) :
    img = plt.imread('./images/'+json_file_list[idx][:-4]+'jpg')
    plt.subplot(2,5,idx+1) 
    plt.imshow(img)
    plt.axis('off')
    #plt.subplots(constrained_layout=True)
    with open ('./labels/'+json_file_list[idx], "r") as json_file :
        info = json.load(json_file)
    GPS = info["images"][0]["GPS"]
    date_created = info["images"][0]["date_created"][:10]
    plt.text(0.5, -0.1, f'Date: {date_created}\nGPS: {GPS}', 
             ha='center', va='top', transform=plt.gca().transAxes, fontsize=10, color='white', bbox=dict(facecolor='black', alpha=0.5))

    #print(f'{idx} - date: {date_created}, GPS: {GPS}')

plt.subplots_adjust(left=0.05, right=0.95, top=0.95, bottom=0.05, wspace=0.1, hspace=-0.5)
plt.show()
