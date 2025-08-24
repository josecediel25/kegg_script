#! bin/env/ python

#! bin/env/ python

from collections import defaultdict
import csv
import pandas as pd

input_file = 'KO-AP_KEGGexport_paralogsUnsummed.csv'
output_file = 'KO-AP_KEGGexport_paralogs_complete_binary.csv'

with open(input_file, 'r') as f:
    reader = csv.reader(f)
    lines = list(reader)

new_lines = []
for line in lines:
    new_columns = line[:3]
    for col in line[3:]:
        if col == "":
            new_columns.append("0")
        else:
            new_columns.append(col)
    new_lines.append(new_columns)

with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(new_lines)

input_file2 = 'KO-AP_KEGGexport_paralogs_complete_binary.csv'
output_file2 = 'KO-AP_KEGGexport_paralogs_complete_paralogs_names.csv'

with open(input_file2, 'r', newline='') as csvfile:
    reader = csv.reader(csvfile)
    rows = list(reader)

new_rows = []
previous_full_row = None

for i, row in enumerate(rows):
    if i < 2:
        new_rows.append(row)
    elif all(cell for cell in row):
        previous_full_row = row
        new_rows.append(row)
    else:
        if previous_full_row:
            new_row = [prev_cell if cell == '' else cell for prev_cell, cell in zip(previous_full_row, row)]
            new_rows.append(new_row)

with open(output_file2, 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerows(new_rows)

input_file3 = 'KO-AP_KEGGexport_paralogs_complete_paralogs_names.csv'
output_file3 = 'KO-AP_KEGGexport_paralogs_complete_summation.csv'

df = pd.read_csv(input_file3, header=1)
grouped = df.groupby(df.iloc[:, 2]).sum()
grouped.index.name = 'Organism/Genes'
grouped.to_csv(output_file3)


