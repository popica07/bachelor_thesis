import pandas as pd
import os

def generate_top_10_features(input_file, output_folder):
    
    data = pd.read_csv(input_file)
    

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    
    top_10_features = [
        'PGA2_inmultit',
        'h_st',
        'PGA1_inmultit',
        'T2',
        'bay2',
        'no_story_2',
        'b_st',
        'T3',
        'T1',
        'no_span_2'
    ]

    target_column = data.columns[-1] 
    top_10_features.append(target_column)


    data_top_10 = data[top_10_features]

    
    output_file = os.path.join(output_folder, 'scenario_top_10_features.csv')
    data_top_10.to_csv(output_file, index=False)

    print(f"Setul de date cu top 10 caracteristici a fost salvat în: {output_file}")


input_file = 'D:/PROIECT LICENTA/csvfinaldate_24features_normalizat_sigmoid.csv'  
output_folder = 'D:/PROIECT LICENTA/Scenarios' 

generate_top_10_features(input_file, output_folder)
