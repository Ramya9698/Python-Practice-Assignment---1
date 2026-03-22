# Q3. API Call — GitHub Profile

import requests
url = "https://api.github.com/users/Ramya9698"
data = requests.get(url).json()

# Print these 6 fields with labels:
# 1. login (username)
# 2. name
# 3. public_repos
# 4. followers
# 5. location (print 'Not set' if None)
# 6. bio (print 'No bio' if None)



login = data.get("login", "Login not set")
name = data.get("name", "Name not set")
public_repos = data.get("public_repos", 0)
followers = data.get("followers", 0)
location = data.get("location")
bio = data.get("bio")

print("Login:", login)
print("Name:", name)
print("Public_Repos", public_repos)
print("Followers:", followers)



# BONUS: If followers > 50, print 'Influencer!'
# If public_repos > 10, print 'Active developer!'

if followers > 50:
    print("Influencer!")
else:
    print("Keep growing!")

if public_repos > 10:
    print("Active developer!")
else:
    print("Just getting started!")

if location is not None:
    print("Location:", location)
else:
    print("Location not set")

if bio is not None:
    print("Bio:", bio)
else:
    print("Bio not set")