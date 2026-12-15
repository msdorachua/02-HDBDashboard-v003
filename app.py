# Import pandas for reading and analysing the CSV file.
import pandas as pd

# Import Streamlit for building the dashboard in a web browser.
import streamlit as st

# Import os so the app can check whether the CSV file exists.
import os


# Set the page title and use the full width of the browser window.
st.set_page_config(page_title="HDB Resale Price Dashboard", layout="wide")


# Add a title and a short introduction at the top of the page.
st.title("HDB Resale Price Dashboard by Dora")
st.write("Explore HDB resale prices using the filters and charts below.")


# Set the name of the CSV file that sits beside this app.py file.
csv_file_name = "hdb_data_fromJan2017onwards.csv"


# Stop with a helpful message if the expected CSV file is missing.
if os.path.exists(csv_file_name) == False:
    st.error("The data file is missing. Put hdb_data_fromJan2017onwards.csv in the same folder as app.py.")
    st.stop()


# Read the CSV file into a pandas DataFrame.
hdb_data = pd.read_csv(csv_file_name)


# Convert resale prices and floor areas to numbers in case the CSV stores them as text.
hdb_data["resale_price"] = pd.to_numeric(hdb_data["resale_price"], errors="coerce")
hdb_data["floor_area_sqm"] = pd.to_numeric(hdb_data["floor_area_sqm"], errors="coerce")


# Remove rows that do not have a resale price or floor area.
hdb_data = hdb_data.dropna(subset=["resale_price", "floor_area_sqm"])


# Create the flat type and town choices for the two dropdown filters.
flat_type_choices = ["All Flat Types"]
flat_type_choices = flat_type_choices + sorted(hdb_data["flat_type"].dropna().unique().tolist())
town_choices = ["All Towns"]
town_choices = town_choices + sorted(hdb_data["town"].dropna().unique().tolist())


# Place the two filters side by side near the top of the dashboard.
filter_columns = st.columns(2)
with filter_columns[0]:
    selected_flat_type = st.selectbox("Flat type", flat_type_choices)
with filter_columns[1]:
    selected_town = st.selectbox("Town", town_choices)


# Start with a copy of all the data so the original data stays unchanged.
filtered_hdb_data = hdb_data.copy()


# Keep only the selected flat type unless the user chooses all flat types.
if selected_flat_type != "All Flat Types":
    filtered_hdb_data = filtered_hdb_data[filtered_hdb_data["flat_type"] == selected_flat_type]


# Keep only the selected town unless the user chooses all towns.
if selected_town != "All Towns":
    filtered_hdb_data = filtered_hdb_data[filtered_hdb_data["town"] == selected_town]


# Show a friendly message and stop before making charts if no rows match the filters.
if filtered_hdb_data.empty:
    st.info("No flats match these filters. Please choose a different flat type or town.")
    st.stop()


# Find the number of matching flats and the median resale price.
number_of_flats_sold = len(filtered_hdb_data)
median_resale_price = filtered_hdb_data["resale_price"].median()


# Find the median resale price for each town and sort from highest to lowest.
median_price_by_town = filtered_hdb_data.groupby("town")["resale_price"].median()
median_price_by_town = median_price_by_town.reset_index()
median_price_by_town = median_price_by_town.sort_values("resale_price", ascending=False)


# Get the town with the highest median resale price.
most_expensive_town = median_price_by_town.iloc[0]["town"]


# Show the three summary cards in one row.
summary_columns = st.columns(3)
summary_columns[0].metric("Number of Flats Sold", f"{number_of_flats_sold:,}")
summary_columns[1].metric("Median Resale Price", f"${median_resale_price:,.0f}")
summary_columns[2].metric("Most Expensive Town", most_expensive_town)


# Prepare the median resale price for each month and put months in date order.
median_price_by_month = filtered_hdb_data.groupby("month")["resale_price"].median()
median_price_by_month = median_price_by_month.reset_index()
median_price_by_month = median_price_by_month.sort_values("month")


# Count the number of flats sold in each month and put months in date order.
flats_sold_by_month = filtered_hdb_data.groupby("month").size()
flats_sold_by_month = flats_sold_by_month.reset_index(name="number_of_flats")
flats_sold_by_month = flats_sold_by_month.sort_values("month")


# Make a random sample of 1,000 flats, or use all rows when there are fewer than 1,000.
if len(filtered_hdb_data) > 1000:
    scatter_data = filtered_hdb_data.sample(n=1000, random_state=42)
else:
    scatter_data = filtered_hdb_data.copy()


# Create two columns so the four charts appear in a two-by-two layout.
first_chart_row = st.columns(2)


# Draw the town median price bar chart in the first chart space.
with first_chart_row[0]:
    st.subheader("Median Resale Price by Town")
    st.bar_chart(
        median_price_by_town,
        x="town",
        y="resale_price",
        color="#9B7ED8",
        sort=False,
        width="stretch"
    )


# Draw the monthly median price line chart in the second chart space.
with first_chart_row[1]:
    st.subheader("Median Resale Price by Month")
    st.line_chart(
        median_price_by_month,
        x="month",
        y="resale_price",
        color="#E196ED",
        width="stretch"
    )


# Create the second row of chart spaces.
second_chart_row = st.columns(2)


# Draw the floor area and resale price scatter chart in the third chart space.
with second_chart_row[0]:
    st.subheader("Floor Area and Resale Price")
    st.scatter_chart(
        scatter_data,
        x="floor_area_sqm",
        y="resale_price",
        color="#8064B5",
        width="stretch"
    )


# Draw the monthly number of flats area chart in the fourth chart space.
with second_chart_row[1]:
    st.subheader("Number of Flats Sold by Month")
    st.area_chart(
        flats_sold_by_month,
        x="month",
        y="number_of_flats",
        color="#D0BDF4",
        width="stretch"
    )


# Sort all matching flats by resale price from highest to lowest.
most_expensive_flats = filtered_hdb_data.sort_values("resale_price", ascending=False)


# Keep only the ten most expensive flats.
most_expensive_flats = most_expensive_flats.head(10)


# Select useful columns for the final table.
table_columns = [
    "month",
    "town",
    "flat_type",
    "block",
    "street_name",
    "storey_range",
    "floor_area_sqm",
    "resale_price"
]
most_expensive_flats = most_expensive_flats[table_columns]


# Display the ten most expensive flats in a responsive table.
st.subheader("10 Most Expensive Flats Sold")
st.dataframe(most_expensive_flats, width="stretch", hide_index=True)
