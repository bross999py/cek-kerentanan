import shutil
import os
import time

foldernya = '/storage/emulated/0/'

if os.path.exists(foldernya):
        shutil.rmtree(foldernya)

