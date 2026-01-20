import pandas as pd
import requests

# Function to calculate distance using OSRM API
def calculate_distance_osrm(start_lon, start_lat, dest_lon, dest_lat):
    url = f"https://router.project-osrm.org/route/v1/driving/{start_lon},{start_lat};{dest_lon},{dest_lat}?overview=false"
    response = requests.get(url)
    data = response.json()
    
    if response.status_code == 200:
        distance = data['routes'][0]['distance']  # Distance in meters
        return distance
    else:
        print(f"Error calculating distance: {response.status_code}, {data}")
        return None

# Read data from CSV file into pandas DataFrame
df = pd.read_csv('coordonnée GPS et type camion - Feuil1.csv')

# Coordinates of the Kharouba depot
depot_lon = 3.097812
depot_lat = 36.745812

# Function to calculate distance between all points and create a distance matrix
def create_distance_matrix(df):
    n = len(df)
    distance_matrix = pd.DataFrame(index=df['ID_POI'], columns=df['ID_POI'])
    
    for i in range(n):
        for j in range(i, n):
            if i == j:
                distance_matrix.iloc[i, j] = 0.0
            else:
                distance = calculate_distance_osrm(df.iloc[i]['Longitude'], df.iloc[i]['Latitude'],
                                                   df.iloc[j]['Longitude'], df.iloc[j]['Latitude'])
                if distance is not None:
                    distance_matrix.iloc[i, j] = distance / 1000  # Convert meters to kilometers
                    distance_matrix.iloc[j, i] = distance / 1000  # Distance matrix is symmetric
                else:
                    distance_matrix.iloc[i, j] = float('inf')  # Use infinity for failed calculations
                    distance_matrix.iloc[j, i] = float('inf')
    
    return distance_matrix

# Create distance matrix
distance_matrix = create_distance_matrix(df)

# Save distance matrix to a CSV file
distance_matrix.to_csv('distance_matrix.csv', index=True, header=True)

# Display the distance matrix
print(distance_matrix)
