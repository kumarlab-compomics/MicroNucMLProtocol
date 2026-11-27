#!/bin/bash

source env/bin/activate

# Declare variables. At minimum, users need to pass the input directory and the desired output location for the json
src={$1}
dst={$2}

# creating a directory to store the output json
outpath=$(dirname "$2")
mkdir $outpath

# Passing the input arguments from the user
# Using the default settings for the tool, which users can customize
python $HOME/MicroNuclei/MicroNuclei_Detection/src/compute_scripts/image_process.py \
--src src --dst dst \
--mode ALL --conf 0.7 --parent edge --apop True --apop_cnt 5 
