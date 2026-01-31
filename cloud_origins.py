# ANDRIX ® 2026 🤙
# 
# Generate 2D or 3D textures for Unity out of math stuff

import math
import random
import numpy as np

from PIL import Image

import OpenEXR

height, width = (1080, 1920)

# Create cloud
def create_cloud (size):
    cloud =  np.zeros((size, size, 3)).astype('float32')
    
    for i in range(0, size):
        for j in range(0, size):
            x = random.random()
            y = random.random()
            z = random.random()
            cloud[i][j] = (x, y, z)
            
    return cloud

# Store pixels
RGB = create_cloud(300)

# Generate EXR file
channels = { "RGB" : RGB }
header = { "compression" : OpenEXR.NO_COMPRESSION,
           "type" : OpenEXR.scanlineimage }

with OpenEXR.File(header, channels) as outfile:
    outfile.write("./output/image.exr")


# img = Image.new("F", (350, 250), 0)

# for i in range(0, 350):
	# img.putpixel((i, 249), 0.343)

# img.save("./output/out.jpg")


