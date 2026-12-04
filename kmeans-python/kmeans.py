import numpy as np
import matplotlib.pyplot as plt
import glob

# https://stackoverflow.com/a/2891805
np.set_printoptions(precision = 2) # Limits the decimals to the value
np.set_printoptions(suppress=True) # Disables scientific notation


MIN_WON_POINTS = 75
avgpoints = np.zeros((6, 3))
wonpoints_cumul = np.zeros((6, 4)) # 4 -> x, y, z, count


# Hardcoded testdata and avgpoints for testing:
# testdata 0-99 -> avgpoint 0, testdata 100-199 -> avgpoint 1 etc.
# testdata  = np.zeros((600, 3))
# testdata[0:100,:]   = np.array((1900,1600,1600))
# testdata[100:200,:] = np.array((1300,1600,1600))
# testdata[200:300,:] = np.array((1600,1900,1600))
# testdata[300:400,:] = np.array((1600,1300,1600))
# testdata[400:500,:] = np.array((1600,1600,1900))
# testdata[500:600,:] = np.array((1600,1600,1300))
# testdata += 20*np.random.randn(600, 3)

# avgpoints[0,:] = np.array((1900,1600,1600))
# avgpoints[1,:] = np.array((1300,1600,1600))
# avgpoints[2,:] = np.array((1600,1900,1600))
# avgpoints[3,:] = np.array((1600,1300,1600))
# avgpoints[4,:] = np.array((1600,1600,1900))
# avgpoints[5,:] = np.array((1600,1600,1300))
# avgpoints += 50*np.random.randn(6, 3)


def init_testdata():
    global testdata
    ROWS_PER_FILE = 100
    
    filelist = sorted(glob.glob('*[0-5]/sensordata_*')) # https://stackoverflow.com/a/3348761
    print(filelist)
    len_filelist = len(filelist)

    testdata = np.zeros((ROWS_PER_FILE * len_filelist, 3))

    for i in range(len_filelist):
        start = ROWS_PER_FILE * i
        end = ROWS_PER_FILE * (i+1)
        testdata[start:end] = np.loadtxt(filelist[i], delimiter=',', skiprows=1, usecols=(2,3,4), dtype=int)



AXIS_MIN = 700
AXIS_MAX = 2500

def random_avgpoints():
    for i in range(len(avgpoints)):
        point = np.array([  np.random.randint(AXIS_MIN, AXIS_MAX+1),
                            np.random.randint(AXIS_MIN, AXIS_MAX+1),
                            np.random.randint(AXIS_MIN, AXIS_MAX+1)])
    
    avgpoints[i,:] = point
        # print(avgpoints[i])


def random_avgpoint(i):
    point = np.array([  np.random.randint(AXIS_MIN, AXIS_MAX+1),
                        np.random.randint(AXIS_MIN, AXIS_MAX+1),
                        np.random.randint(AXIS_MIN, AXIS_MAX+1)])
    
    avgpoints[i,:] = np.array(point)
        # print(avgpoints[i])


# https://www.geeksforgeeks.org/maths/3d-distance-formula/
def calc_dist_cumul():
    global wonpoints_cumul
    for i in range(len(testdata)):

        distances = np.zeros(6)
        for j in range(len(avgpoints)):
            distances[j] = np.sqrt(np.sum(np.power(testdata[i] - avgpoints[j], 2)))

        closest_avgpoint_i = np.argmin(distances)
        # print(f"The closest avgpoint to measurement {i} is at index {closest_avgpoint_i}"
        #       f" with the distance of {distances[closest_avgpoint_i]}")

        wonpoints_cumul[closest_avgpoint_i, :3] += testdata[i]
        wonpoints_cumul[closest_avgpoint_i, 3] += 1
        # print(f"wonpoints_cumul[{closest_avgpoint_i}] new values: {wonpoints_cumul[closest_avgpoint_i, :]}")

    for k in range(len(avgpoints)):
        count = wonpoints_cumul[k, 3]
        if(count < MIN_WON_POINTS):
            print(f"avgpoint {k} did not won enough points. Moving it and recalculating...")
            random_avgpoint(k)
            wonpoints_cumul[:, :] = 0
            calc_dist_cumul()           


def calc_final_avgpoints():
    global avgpoints
    for i in range(len(avgpoints)):
        count = int(wonpoints_cumul[i, 3])
        avgpoints[i, :] = wonpoints_cumul[i, :3] / count
        avgpoints = np.int_(np.round(avgpoints)) # https://www.geeksforgeeks.org/python/how-to-convert-numpy-array-of-floats-into-integers/#:~:text=Using%20np%2Eint%5F%28%29
        print(f"avgpoint {i}: {avgpoints[i, :3]} - won {count} measurements")


def sort_final_avgpoints():
    global avgpoints
    sorted = np.zeros((6, 3))
    
    j = 0
    for i in range(0, len(avgpoints), 2):
        sorted[i] = avgpoints[np.argmax(avgpoints[:, j])]
        sorted[i+1] = avgpoints[np.argmin(avgpoints[:, j])]
        j+=1

    avgpoints = np.int_(np.round(sorted))

    directionlabels = ['x up', 'x down', 'y up', 'y down', 'z up', 'z down']
    print("\nFinal sorted avgpoints (note that the indexing probably differs from former):")
    for i in range(len(avgpoints)):
        print(f"avgpoint {i} -> {directionlabels[i]}:\t{avgpoints[i]}")


def arr_2d_to_c_file(array_in, filename_out:str, arrayname_out:str, dtype_out:str):
    d1 = array_in.shape[0]
    d2 = array_in.shape[1]
    # print("shapes: ", d1, d2)

    with open(filename_out, "w", newline="", encoding="utf-8") as f:
        # Double curly braces in f-string: https://stackoverflow.com/a/5466478
        f.write(f"#pragma once\n\n{dtype_out} {arrayname_out}[{d1}][{d2}] = {{\n\t{{")

        for i in range(d1):
            for j in range(d2):
                f.write(f" {array_in[i, j]}")

                # This is just formatting; works with C straight away.
                if j < d2-1:
                    f.write(",")
                elif j == d2-1 and i < d1-1:
                    f.write(" },\n\t{")
                else:
                    f.write(" },\n};\n")
        f.close()


init_testdata()
random_avgpoints()
calc_dist_cumul()
calc_final_avgpoints()
sort_final_avgpoints()


# !! "secret" in the name ignores the file for git.
# Rename the final file.
arr_2d_to_c_file(avgpoints, "avgpoints.h", "CP", "static const int")


colors = [
    'red', 'darkred', 'green', 'darkgreen',
    'blue', 'darkblue', 'white', 'black'
]

labels = [
    'X max', 'X min',
    'Y max', 'Y min',
    'Z max', 'Z min'
]

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

# This along zorder field in scatters bring avgpoints in front
ax.computed_zorder=False

for i in range(6):
    start = i * 100
    end = (i + 1) * 100

    ax.scatter(
        testdata[start:end, 0],
        testdata[start:end, 1],
        testdata[start:end, 2],
        c=colors[i],
        label=labels[i],
        s=20,
        alpha=0.25,
        zorder=1
    )

for i in range(6):
    start = i 
    end = (i + 1)

    ax.scatter(
        avgpoints[start:end, 0],
        avgpoints[start:end, 1],
        avgpoints[start:end, 2],
        c=colors[6],
        marker="D",
        edgecolors=colors[7],
        s=20,
        alpha=1,
        zorder=10
    )

ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

ax.set_title('3D Dot Cloud')
ax.legend()

ax.set_box_aspect([1, 1, 1])

plt.tight_layout()

# Linux: https://stackoverflow.com/questions/77507580/userwarning-figurecanvasagg-is-non-interactive-and-thus-cannot-be-shown-plt-sh#comment138759918_77644828
plt.show()