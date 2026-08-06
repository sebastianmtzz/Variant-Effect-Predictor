import pandas as pd
from parser import extract_snps
import requests as rq
import os


def clean_data(dict):
    """
    EXPLAIN
    """
    
    df = pd.DataFrame(dict)
    #convert columns to floats
    cols = ['NS','DP','AF','DB','H2']
    df[cols] = df[cols].astype(float)

    #convert cols to ints
    df['POS'] = df['POS'].astype(int)
 

    
    return df

def fetch_variant_data():
    """
    EXPLAIN
    """
    parms = {

        'q' :

    }
    response = rq.get("http://myvariant.info/v1/query",params=)
    data = response.json()


if __name__ == "__main__":

    #following code is needed in order for debugger to run succesfully bc VScode cant see where example.vcf is unless full file path is given

    script_directory = os.path.dirname(__file__) #gets the path to the current file without the actual file (parser.py) at the end
    
    absolute_file_path = os.path.join(script_directory, 'example.vcf') #joins the file path that went to py file to the vcf file

    my_data = extract_snps(absolute_file_path) #send absolute file path into function

    df = clean_data(my_data)
    

    print(df)