import os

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

                info = getInfo(chop_str[7]) #sends the element that holds the INFO column 

                core_data =  [chop_str[0], chop_str[1], chop_str[3], chop_str[4]] #grabs only core 4 items from data row. (CHROM,POS,REF,ALT)


                if ( len(core_data[2]) == 1 and core_data[2] != '.' ) and ( len(core_data[3]) == 1 and core_data[3] != '.' ): #checks to see if the length of the mutation is 1 (means its a SNP)

                    snps.append(core_data) #if the mutation is a SNP, then add it to the snps list.


        

        return snps


def getInfo(info_col):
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


    return inf_dict


if __name__ == "__main__":

    #following code is needed in order for debugger to run succesfully bc VScode cant see where example.vcf is unless full file path is given

    script_directory = os.path.dirname(__file__) #gets the path to the current file without the actual file (parser.py) at the end
    
    absolute_file_path = os.path.join(script_directory, 'example.vcf') #joins the file path that went to py file to the vcf file

    my_data = extract_snps(absolute_file_path) #send absolute file path into function

    print(my_data)








