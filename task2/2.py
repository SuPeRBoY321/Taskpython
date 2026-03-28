import subprocess

resy = subprocess.run(['vmstat', '1', '3'], capture_output=True, text=True)

lines = resy.stdout.splitlines()

header_line = lines[1].split()

data_lines = lines[2:]

for line in data_lines:
    columns = line.split()
    wa = columns[15]
    print(f"wa: {wa}")
