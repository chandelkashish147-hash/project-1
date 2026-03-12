import requests
import folium
import geocoder
import webbrowser

print("🌍 IP GEOLOCATION TRACKER 📍")
print("----------------------------------")

# Get user's public IP location
g = geocoder.ip('me')

# Check if location was found
if g.latlng is None:
    print("❌ Unable to fetch location. Check internet connection.")
else:
    lat = g.latlng[0]
    lon = g.latlng[1]

    # Fetch more location details
    url = "http://ip-api.com/json/"
    data = requests.get(url).json()

    city = data['city']
    country = data['country']
    isp = data['isp']
    ip = data['query']

    print(f"🖥️ Your IP Address: {ip}")
    print(f"🏙️ City: {city}")
    print(f"🌎 Country: {country}")
    print(f"📡 ISP: {isp}")
    print(f"📍 Latitude: {lat}")
    print(f"📍 Longitude: {lon}")

    # Create map
    map = folium.Map(location=[lat, lon], zoom_start=12)

    folium.Marker(
        [lat, lon],
        popup=f"📍 You are here!\n{city}, {country}",
        tooltip="Click for location info"
    ).add_to(map)

    map.save("location_map.html")

    print("🗺️ Map created successfully!")
    webbrowser.open("location_map.html")


    

