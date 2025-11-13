import pandas as pd

data = pd.read_csv('USPresidency.csv', sep=',')


#Create separate dataframes for Incumbent and Challenger
incumbent_data = data[data['Target'] == 1]
challenger_data = data[data['Target'] == 0]

#Converts data to ARFF format
def to_arff(df, filename):
    with open(filename, 'w') as f:
        f.write("@RELATION US_Presidency\n")
        for q in range(1, 13):
            f.write(f"@ATTRIBUTE Q{q} {{0, 1, ?}}\n")
        f.write("@DATA\n")
        for _, row in df.iterrows():
            line = ', '.join(str(int(x)) if x != 0 else '?' for x in row[1:13])
            f.write(f"{line}\n")

#Save the ARFF files to the exact names specified in the assignment
to_arff(incumbent_data, 'US-Incumbent.arff')
to_arff(challenger_data, 'US-Challenger.arff')
