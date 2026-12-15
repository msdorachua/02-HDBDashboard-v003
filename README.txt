HDB RESALE PRICE DASHBOARD
==========================

Files included
--------------
app.py
hdb_data_fromJan2017onwards.csv
requirements.txt
.streamlit/config.toml

The CSV included in this ZIP is a small sample so you can test the dashboard.
Replace it with your full hdb_data_fromJan2017onwards.csv file when ready.
Keep the exact CSV filename and place it beside app.py.

INSTALL AND RUN
---------------

1. Open Command Prompt and switch on your existing Python 3.12 virtual environment by typing:
   activate
   Check that (venv_py312) appears at the start of the Command Prompt line.
   Do this before installing packages or running the app.

2. Download hdb_resale_price_dashboard.zip and unzip all its contents into:
   C:\pythoncourse\apps\02-HDBDashboard

3. In Command Prompt, move into the app folder by typing:
   cd /d C:\pythoncourse\apps\02-HDBDashboard

4. Install the required packages inside the active venv_py312 environment by typing:
   python -m pip install -r requirements.txt

5. Start the dashboard by typing:
   python -m streamlit run app.py

6. Wait for Streamlit to open the dashboard in your web browser.
   If it does not open automatically, copy the Local URL shown in Command Prompt into your browser.

7. To use your own HDB data, put your full CSV file in:
   C:\pythoncourse\apps\02-HDBDashboard
   Name the file exactly:
   hdb_data_fromJan2017onwards.csv
   It must contain these columns:
   month, town, flat_type, block, street_name, storey_range, floor_area_sqm,
   flat_model, lease_commence_date, remaining_lease, resale_price

NOTES
-----
- The app.py file and CSV file must stay together in C:\pythoncourse\apps\02-HDBDashboard.
- The existing venv_py312 environment stays outside the app folder; do not move it into the app folder.
- The app uses Streamlit's built-in charts and pandas.
- The app uses a wide page layout and responsive chart/table widths.
