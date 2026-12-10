PySakay – Para Po! Jeepney Route Finder
1. Project Description
PySakay is a Python-based, text-driven Jeepney Route Finder developed for CMSC 202. It helps commuters identify possible jeepney routes between their chosen origin and destination. The system finds possible paths, considers route connections and transfers, and calculates estimated fares based on the group's computed fare settings.
It also includes an Administrative Mode for managing stops and route connections.

2. Project Information

   •	Course: CMSC 202

   •	Project Option: Option A – Para Po! Jeepney Route Finder

   •	Group: Group 12 – PySakay

   •	Group Seed: 7614

3. Group Members and Responsibilities

   Member	Assigned Module / Responsibility


   Marizen Simon	Main Program and Settings (main.py, settings.py)


   Jess David Doria	Trip History (trip_history.py)


   Blessed Valencia	Network Management (network.py)


   Lea Valdez	Route Finder (route_finder.py)


   Kristel Hernandez	Administrative Functions (admin.py)


   Jethneil Joem Calayan	Path Finder (path_finder.py)


   Romilton Sumawang	Fare Calculation (fare.py)


   Jessamaine Tangoan	Ride Grouping and Transfers (rides.py)

4. Computed Fare Settings

   •	Base Fare: ₱15.00

   •	Base Distance: 3 km

   •	Additional Fare: ₱2.00 per extra km

   •	Passenger Discount: 15%

5. Main Features

   •	Find a Route – Allows users to enter their origin and destination and view possible paths.

   •	View All Stops – Displays the available stops in the system.

   •	Admin Mode – Allows administrators to add and remove stops and route segments.

   •	Most Searched Destinations – Displays the five most frequently searched destinations.

   •	Exit – Closes the application.

6. Administrative Functions

   The Admin Mode includes the following operations:
   
   •	Add new stops while checking for duplicate entries.
   
   •	Remove existing stops and automatically remove connected route segments.
   
   •	Add one-way or two-way route segments.
   
   •	Validate route distances greater than 0 km with one decimal place.
   
   •	Remove existing route segments.
   
   •	Save updated stop and route records to the corresponding CSV files.

7. Project Requirements Checklist

   The following items should be checked against the final submitted version:

   •	Main menu and program navigation

   •	Load stops and route data from CSV files

   •	Find possible paths between an origin and destination

   •	Display available stops

   •	Calculate fares and passenger discounts

   •	Identify rides and transfers

   •	Display the three recommended route options

   •	Save trip search history

   •	Display the five most searched destinations

   •	Add and remove stops through Admin Mode

   •	Add and remove one-way and two-way route segments

   •	Validate user inputs and distances

   •	Handle invalid inputs and missing data files

8. Technologies Used

      •	Python 3
   
      •	CSV file handling
   
      •	Python Standard Library

9. How to Run

      •	Clone or download the project repository.
   
      •	Open the project folder in your terminal.
   
      •	Make sure the Data folder contains the required CSV files.
   
      •	Run the application:
      python3 main.py

10. Project Structure

PySakay_CMSC_202_Project/

│

├── README.txt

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

├── sample_outputs/

├── versions/

├── Contribution_Log.csv

└── version_log.txt

11. AI Use Disclosure

The group used AI-assisted tools, specifically ChatGPT (OpenAI) and Claude (Anthropic), as supporting tools during the development of PySakay. These tools assisted the members in understanding programming concepts, reviewing code, troubleshooting errors, improving program functionality, and preparing project documentation.

All group members are responsible for understanding, reviewing, testing, and verifying their respective contributions and the final program. The AI-generated suggestions and outputs were evaluated and modified as necessary to ensure their accuracy and suitability for the project.

12. Demonstration Video

YouTube Link: 

The demonstration video presents the PySakay system, its main features, and the contributions of the group members.

