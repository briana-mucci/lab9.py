import numpy as np

# Function 1: Read values from a file into an array
# This function reads numerical values from a text file and stores them in a NumPy array.
def read_values_from_file(filename):
    data=np.loadtxt(filename)
    return data
values=read_values_from_file(r"C:\Users\6317307\Downloads\values.txt")
print(values)

# Function 2: Read Oscillatory Wave Data and Compute Statistics
# This function reads a file containing wave data with length and amplitude values into a NumPy array.
# It also computes the mean and maximum amplitude.
def read_oscillatory_wave_data(filename):
    data= np.loadtxt(r"C:\Users\6317307\Downloads\wave_data.csv", delimiter=',')
    lengths = data[:, 0]
    amplitudes = data[:, 1]
    mean_amplitude = np.mean(amplitudes)    
    max_amplitude = np.max(amplitudes)
    return lengths, mean_amplitude, max_amplitude

lengths, mean_amplitude, max_amplitude = read_oscillatory_wave_data(r"C:\Users\6317307\Downloads\wave_data.csv")
print(max_amplitude, mean_amplitude)

# Function 3: Read Standing Wave Data and Compute Wave Speed
# This function reads a file containing standing wave data with length and tension values into a NumPy array.
# It also computes the wave speed using v = sqrt(T/μ), where μ = mass per unit length (assumed to be 1 for simplicity).
def read_standing_wave_data(filename):
    return np.array([]), 0
