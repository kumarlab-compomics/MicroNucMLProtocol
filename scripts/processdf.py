import pandas as pd
import numpy as np
from sys import argv
import json
import ast
from collections import Counter

# Importing the prediction tsv and metadata sheet
pred = pd.read_csv(str(argv[1]), sep='\t')
meta = pd.read_csv(str(argv[2]), sep=',')

# Merging the two using the "image" column
pred = pd.merge(pred, meta, on="image", how="inner")

# Required processing which extracts MN/all nuclei
if type(pred.nuclei.loc[0]) == str:
    pred['nuclei'] = pred['nuclei'].apply(ast.literal_eval)
    pred['micronuclei'] = pred['micronuclei'].apply(ast.literal_eval)
        
pred['totalnuc'] = [len(x['coord']) for x in pred['nuclei']]
pred['totalmn'] = [len(x['coord']) for x in pred['micronuclei']]
pred['mnpernuc'] = np.where( pred['totalnuc'] > 0, pred['totalmn'] / pred['totalnuc'], np.nan )  

# Saving the final processed dataframe
pred.to_csv('./MicroNucMLProtocol/output/ProcessedExample.tsv', sep='\t', index=False)
