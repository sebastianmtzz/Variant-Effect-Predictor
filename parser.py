def extract_snps(file_name):
    """
    Reads in a .vcf file, skips metadata, parses the file and extracts only the true SNPs.
    """

    snps = []

    with open(file_name, 'r') as file: #with makes it so you dont have to worry about closing file, it does it for you

        for line in file: #loops through each line in file

            if line[0] != '#': #checks if the line is metadata, only goes through if it ISNT metadata

                line = line.strip() #strips away any spaces or \n or tabs at the start or end

                chop_str = line.split('\t') #split the string up by the \t that seperate the items. Makes it into list of each column

                core_data =  [chop_str[0], chop_str[1], chop_str[3], chop_str[4]] #grabs only core 4 items from data row. (CHROM,POS,REF,ALT)


                if ( len(core_data[2]) == 1 and core_data[2] != '.' ) and ( len(core_data[3]) == 1 and core_data[3] != '.' ): #checks to see if the length of the mutation is 1 (means its a SNP)

                    snps.append(core_data) #if the mutation is a SNP, then add it to the snps list.


        

        return snps

if __name__ == "__main__":

    my_data = extract_snps('example.vcf')
    print(my_data)





