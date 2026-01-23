from pathlib import Path
import os
import shutil

#this displays the file info
p = Path(r"C:/Users/real time/Desktop/RateSmash")

print(p.name)
print(p.suffix)
print(p.exists())

#these lines copy the folder and zip it respectively
shutil.copytree(r"C:/Users/real time/Desktop/RateSmash", r"C:\Users\real time\Desktop\Ctest")
shutil.make_archive(r"Test1",'zip',r"C:/Users/real time/Desktop/RateSmash" )
