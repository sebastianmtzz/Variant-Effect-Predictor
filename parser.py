import os
import pandas as pd

def extract_snps(file_name):
    """
    Reads in a .vcf file, skips metadata, parses the file and extracts only the true SNPs.
    """

    snps = []

    with open(file_name, 'r') as file: #with makes it so you dont have to worry about closing file, it does it for you

        for line in file: #loops through each line in file

            if line[0] != '#': #checks if the line is metadata, only goes through if it ISNT metadata

                line = line.strip() #strips away any spaces or \n or tabs at the start or end

                chop_str = line.split('\t') #split the string up by the \t that seperate the items. Makes each column into an element in a list.

               #retrieve data from parsed string and save as variables
                ref = chop_str[3] 
                alt = chop_str[4]

                if ( len(ref) == 1 and ref != '.' ) and ( len(alt) == 1 and alt != '.' ): #checks to see if the length of the mutation is 1 (means its a SNP)

                    info = get_info(chop_str[7]) #sends the element that holds the INFO column and returns all INFO into key value pairs as dict.

                    chrom = chop_str[0]
                    pos = chop_str[1]

                    core_data = { #dictionary that holds core elements of a SNP in key value pairs

                        'CHROM' : chrom,
                        'POS' : pos,
                        'REF' : ref,
                        'ALT' : alt

                    }

                    core_data.update(info)#add the info dictionary that you made onto the dictionary

                    snps.append(core_data) #if the mutation is a SNP, then add it to the snps list. snps is a list of dictionaries





        

        return snps


def get_info(info_col):
    """"
    Parses out the INFO column and inputs elements into dictionary
    """
    info = info_col.split(';')

    inf_dict = {}

    for x in info:

        if '=' in x :

            key_val = x.split('=')
            inf_dict.update( {key_val[0] : key_val[1]} )
            #add key_val[0] and [1] into a dictionary 

        else:

            inf_dict.update( {x : '.'})


    return inf_dict#returns a dictionary 


def data_frame(dict):
    """
    EXPLAIN
    """
    df = pd.DataFrame(dict)
    




#"bouncer" makes sure that code wont run everytime you import it into something, only will run if the main file you send  in terminal is parser.py
if __name__ == "__main__":

    #following code is needed in order for debugger to run succesfully bc VScode cant see where example.vcf is unless full file path is given

    script_directory = os.path.dirname(__file__) #gets the path to the current file without the actual file (parser.py) at the end
    
    absolute_file_path = os.path.join(script_directory, 'example.vcf') #joins the file path that went to py file to the vcf file

    my_data = extract_snps(absolute_file_path) #send absolute file path into function

    data_frame(my_data)

    print(my_data)








