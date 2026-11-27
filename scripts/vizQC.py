import pandas as pd
import numpy as np
from sys import argv
import matplotlib.pyplot as plt
from matplotlib import patches
import os
import ast

def cropping(list_loc, list_crop):
    # Clip boxes to the displayed region
    xmin = max(list_loc[0], list_crop[0])
    xmax = min(list_loc[1], list_crop[1])
    ymin = max(list_loc[2], list_crop[2])
    ymax = min(list_loc[3], list_crop[3])
    w = xmax - xmin
    h = ymax - ymin
    return [xmin, ymin, w, h,]

# Importing the image of interest
final = pd.read_csv(str(argv[1]), sep='\t')
if type(final.nuclei.loc[0]) == str:
    final['nuclei'] = final['nuclei'].apply(ast.literal_eval)
    final['micronuclei'] = final['micronuclei'].apply(ast.literal_eval)

img_path = str(argv[2])
crop_x_start, crop_y_start = int(argv[3]), int(argv[4])
crop_x_end, crop_y_end = int(argv[5]), int(argv[6])

# Plotting the input image using the cropping coordinates
fig, ax = plt.subplots(nrows=1, ncols=1, figsize=(15,15))
img = plt.imread(img_path)
ax.imshow(img)
ax.set_xlim(crop_x_start, crop_x_end)
ax.set_ylim(crop_y_end, crop_y_start)

# Loop through all the predicted MN, to identify those that fall within the cropping coordinates. Plot these in white
for i in final[final['image'].str.contains(os.path.basename(img_path))]['micronuclei'].iloc[0]['bbox']:
    xmin, ymin, xmax, ymax = i

    # Skip boxes outside the displayed region
    if xmax < crop_x_start or ymax < crop_y_start or xmin > crop_x_end or ymin > crop_y_end:
        continue

    xmin, ymin, w, h = cropping([xmin, xmax, ymin, ymax], [crop_x_start, crop_x_end, crop_y_start, crop_y_end])
    box = patches.Rectangle((xmin, ymin), w,h,edgecolor='white',facecolor='none',linewidth=2)
    ax.add_patch(box)

# Repeat the above using the nuclei. Plotting in cyan  
for i in final[final['image'].str.contains(os.path.basename(img_path))]['nuclei'].iloc[0]['bbox']:
    xmin, ymin, h, w = i
    xmax, ymax = xmin+h, ymin+w

    if xmax < crop_x_start or ymax < crop_y_start or xmin > crop_x_end or ymin > crop_y_end:
        continue
        
    xmin, ymin, w, h = cropping([xmin, xmax, ymin, ymax], [crop_x_start, crop_x_end, crop_y_start, crop_y_end])

    box = patches.Rectangle((xmin, ymin),w, h, edgecolor='c',facecolor='none',linewidth=2)
    ax.add_patch(box)

plt.savefig('./MicroNucMLProtocol/output/QCprediction.pdf')
