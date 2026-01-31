# ANDRIX ® 2026 🤙
# 
# Generate 2D or 3D textures for Unity out of math stuff

import math
import random
import numpy as np
import OpenEXR

# Create cloud
def create_cloud (size):
    cloud =  np.zeros((size, size, size, 3)).astype('float32')
    
    print("Creating a cloud of size " + str(size) + " x " + str(size) + " x " + str(size))
    
    for i in range(0, size):
        for j in range(0, size):
            for k in range(0, size):
                x = random.random()
                y = random.random()
                z = random.random()
                cloud[i][j][k] = (x, y, z)
    
    return cloud

# p is dimension of distance
def get_sum_of_distances(point, cloud, p):
    size = cloud.shape[0]
    len = size * size * size
    
    # print("Cloud size is " + str(size) + " x " + str(size) + " x " + str(size))
    
    sum_of_dists = 0
    
    for ci in range(0, size):
        for cj in range(0, size):
            for ck in range(0, size):
                cloud_point = cloud[ci][cj][ck]
                dx = abs(point[0] - cloud_point[0])
                dy = abs(point[1] - cloud_point[1])
                dz = abs(point[2] - cloud_point[2])
                sum_of_dists += ((dx ** p) + (dy ** p) + (dz ** p)) ** (1/p)
    
    # print("Sum of dists is " + str(sum_of_dists))
    
    return sum_of_dists
    
def get_cloud_center (cloud, distance_power, candidates_dimension):
    dim = cloud.shape[0]
    candim = candidates_dimension
    pop = candim ** 3
    print("Proposing " + str(pop) + " center candidates...")
    
    # Spawn grid of candidates
    # for each candidate scan whole cloud to get sum of distances
    wannabes = np.zeros((candim, candim, candim))
    
    min_dist = 99999999
    wannabe = [0, 0, 0]
    
    for i in range(0, candim):
        for j in range(0, candim):
            for k in range(0, candim):
                x = i / candim
                y = j / candim
                z = k / candim
                dist = get_sum_of_distances((x, y, z), cloud, 2)
                if (dist < min_dist):
                    min_dist = dist
                    wannabe = [x, y, z]
                
    print("Sums of distances for p = " + str(p) + " is minimal for " + str(min_dist) + " won by " + str(wannabe))
    
def imagify_cloud (cloud):
    # Compute required img size
    dim = cloud.shape[0]
    pixel_nb = dim ** 3
    img_size = math.ceil(pixel_nb ** (1/2))
    img =  np.zeros((img_size, img_size, 3)).astype('float32')
    
    count = 0
    for ci in range(0, dim):
        for cj in range(0, dim):
            for ck in range(0, dim):
                img_x_pos = count % img_size
                img_y_pos = math.floor(count / img_size)
                cloud_point = cloud[ci][cj][ck]
                img[img_x_pos][img_y_pos] = (cloud_point[0], cloud_point[1], cloud_point[2])
                count += 1
        
    return img
    
# Store pixels
population = 1000
size = math.ceil(population ** (1/3))
cloud = create_cloud(size)
p = 2.1
candidates_dimension = 15
get_cloud_center(cloud, p, candidates_dimension)
img = imagify_cloud(cloud)


# Generate EXR file
channels = { "RGB" : img }
header = { "compression" : OpenEXR.NO_COMPRESSION,
           "type" : OpenEXR.scanlineimage }

with OpenEXR.File(header, channels) as outfile:
    outfile.write("./output/cloud-" + str(size) + ".exr")
