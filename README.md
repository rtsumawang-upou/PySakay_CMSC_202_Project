PySakay – Para Po! Jeepney Route Finder

Project Description

PySakay is a Python-based, text-driven Jeepney Route Finder developed for CMSC 202. It aims to help commuters identify possible jeepney routes between their chosen origin and destination. The system finds possible paths, considers route connections, and calculates estimated fares based on the group's computed fare settings.

It also includes an Administrative Mode for managing stops and route connections.

Project Information
•	Course: CMSC 202
•	Project Option: Option A – Para Po! Jeepney Route Finder
•	Group: Group 12 – PySakay
•	Group Seed: 7614

Computed Fare Settings

Base Fare	= ₱15.00
Base Distance	= 3 km
Additional Fare	= ₱2.00 per extra km
Passenger Discount = 15%

Main Features
1.	Find a Route – Allows users to enter their origin and destination and view possible paths.
2.	View All Stops – Displays the available stops in the system.
3.	Admin Mode – Allows administrators to add and remove stops and route segments.
4.	Most Searched Destinations – Displays the five most frequently searched destinations.
5.	Exit – Closes the application.
   
Administrative Functions

The Admin Mode includes the following operations:
•	Add new stops while checking for duplicate entries.
•	Remove existing stops and automatically remove all route segments connected to them.
•	Add one-way or two-way route segments.
•	Validate that route distances are greater than 0 km and entered to one decimal place.
•	Remove existing route segments.
•	Save updated stop and route records to the corresponding CSV files.

Project Structure

PySakay_CMSC_202_Project/
│
├── README.md
├── main.py
├── admin.py
├── network.py
├── settings.py
├── trip_history.py
├── route_finder.py
├── path_finder.py
├── fare.py
├── rides.py
│
├── Data/
│   ├── stops.csv
│   ├── routes.csv
│   └── trip_history.csv
│
├── versions/
├── Contribution_Log.csv
└── version_log.txt


Technologies Used
•	Python 3
•	CSV file handling
•	Python Standard Library

How to Run
1.	Clone or download the project repository.
2.	Open the project folder in your terminal.
3.	Make sure the Data folder contains the required CSV files.
4.	Run the application: python3 main.py
   
Repository Contents
This repository contains the source code, CSV data files, project documentation, contribution records, and development versions of PySakay.
