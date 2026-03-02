import os
import shutil

folder = "."

waveform_extensions = (".vcd", ".fsdb", ".wlf")

for file in os.listdir(folder):

    if file.endswith(waveform_extensions):

        os.makedirs("waveforms", exist_ok=True)

        shutil.move(file, "waveforms/" + file)

        print("Moved:", file)

print("Waveform organization complete")