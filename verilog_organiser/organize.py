import os
import shutil

folder = "verilog_organiser"

for file in os.listdir(folder):

    if file.endswith(".v"):
        os.makedirs(folder + "/verilog", exist_ok=True)
        shutil.move(folder + "/" + file, folder + "/verilog/" + file)

    elif file.endswith(".sv"):
        os.makedirs(folder + "/systemverilog", exist_ok=True)
        shutil.move(folder + "/" + file, folder + "/systemverilog/" + file)

    elif file.endswith(".vcd"):
        os.makedirs(folder + "/waveforms", exist_ok=True)
        shutil.move(folder + "/" + file, folder + "/waveforms/" + file)

    elif file.endswith(".log"):
        os.makedirs(folder + "/logs", exist_ok=True)
        shutil.move(folder + "/" + file, folder + "/logs/" + file)

print("Files organized successfully")