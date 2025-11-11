#import module
import streamlit as st
#Title
st.title("Hello Streamlit!")
#Header and Subheader:
st.header("Welcome to Your First Streamlit App") #: Adds a section header
st.subheader("This is a subheader")
#Text
st.text("This is your first interactive data app using Python!") #: Displays text
st.text_area('Description') #Description area

st.success("Dinner is ready")
st.error("it got burned")
st.info("we order pizza")
st.warning("it is expensive")

from PIL import Image # Import Image from Pillow
img = Image.open("images.jpg") # Open the image file
st.image(img, width=200) # Display the image with a specified width

if st.checkbox("Show/Hide"):
# display the text if the checkbox returns True value
    st.text("Showing the widget")


# Create a radio button to select gender
status = st.radio("Select Gender: ", ('Male', 'Female'))
if (status == 'Male'):
    st.success("Male")
else:
    st.success("Female")
    

if (status == 'Male'):
    st.error("Male")
else:
    st.success("Female")
st.title("Selection Box:")
# Create a dropdown menu for selecting a hobby
hobby = st.selectbox("Hobbies: ", ['Dancing', 'Reading', 'Sports'])
# Display the selected hobby
st.write("Your hobby is: ", hobby)
hobbies= st.multiselect("Select Your Hobbies:", ['Dancing', 'Reading', 'Sports'])# Display the number of selected hobbies
st.write("You selected", len(hobbies), 'hobbies')
if(st.button("About")):
    st.text("Welcome To Gomycode!!!")

st.write(range(10))

# DATAFRAME
import pandas as pd
import numpy as np
df=pd.DataFrame(data=np.random.randn(100,3),columns=["A","B","c"])
st.dataframe(df.head(5))



name =st.text_input("enter you name ")
if (st.button("submit")):
    st.success(f"hello, {name}")

st.date_input("enter ur birth ")
st.time_input("meeting time ")
st.number_input("pick a number")

evel = st.slider("Choose a level", min_value=1, max_value=500)
# Display the selected level
st.write(f"Selected level: {evel*2}")


# Tunisia approximate coordinates (centered near Tunis)
tunisia_lat = 36.8 # latitude
tunisia_lon = 10.18 # longitude

# Create random data around Tunisia
# Tunisia approximate coordinates (centered near Tunis)
tunisia_lat = 36.8 # latitude
tunisia_lon = 10.18 # longitude
# Create random data around Tunisia
map_data = pd.DataFrame(
  np.random.randn(1000, 2) / [50, 50] + [tunisia_lat, tunisia_lon],
  columns=['lat', 'lon']
)
# Display the map
st.map(map_data, zoom=6)