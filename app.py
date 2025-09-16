import streamlit as st
import requests

st.title("🌍 Air Quality Visualizer")
st.markdown("### Built by Harmil 🚀")

# Step 1: Try to fetch cities from API
city_list = []
try:
    cities_url = "https://api.openaq.org/v2/cities?country_id=IN&limit=200"
    cities_response = requests.get(cities_url, timeout=10).json()
    city_list = [c["city"] for c in cities_response.get("results", [])]
except Exception as e:
    st.warning("⚠️ Could not fetch city list from API, using fallback list.")

# Step 2: If API fails, use fallback popular cities
if not city_list:
    city_list = ["Delhi", "Mumbai", "Chennai", "Kolkata", "Bengaluru", "Hyderabad", "Ahmedabad", "Lucknow"]

# Step 3: Dropdown for city selection
selected_city = st.selectbox("Choose a city:", sorted(city_list))

# Step 4: Fetch air quality data for selected city
if selected_city:
    try:
        data_url = f"https://api.openaq.org/v2/latest?city={selected_city}&limit=5"
        data_response = requests.get(data_url, timeout=10).json()
        results = data_response.get("results", [])

        if results:
            st.success(f"✅ Air quality data for {selected_city}")
            for location in results:
                st.write(f"📍 **Location:** {location['location']}")
                for m in location["measurements"]:
                    st.write(f"- {m['parameter']}: {m['value']} {m['unit']}")
                st.write("---")
        else:
            st.error(f"⚠️ No data available for {selected_city} right now.")
    except Exception as e:
        st.error(f"⚠️ Error fetching data: {e}")
