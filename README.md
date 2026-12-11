# PySakay – Para Po! Jeepney Route Finder

> CMSC 202 Final Project · Group 12 – PySakay · Option A · Group Seed 7614

---

## 1. Project Description

PySakay is a Python-based, text-driven Jeepney Route Finder developed for CMSC 202. It helps commuters identify possible jeepney routes between their chosen origin and destination. The system finds possible paths, considers route connections and transfers, and calculates estimated fares based on the group's computed fare settings. It also includes an administrative mode for managing stops and route connections.

---

## 2. Project Information

| Item           | Details                                   |
|----------------|-------------------------------------------|
| Course         | CMSC 202                                  |
| Project Option | Option A – Para Po! Jeepney Route Finder  |
| Group          | Group 12 – PySakay                        |
| Group Seed     | 7614                                      |

---

## 3. Group Members and Responsibilities

| Member                | Role                     | Assigned Module / Responsibility                  |
|-----------------------|--------------------------|---------------------------------------------------|
| Jess David Doria      | Team Lead                | Trip History (`trip_history.py`)                  |
| Marizen Simon         | Integration Lead         | Main Program and Settings (`main.py`, `settings.py`) |
| Blessed Valencia      | Data and Files Lead      | Network Management (`network.py`)                 |
| Lea Valdez            | Quality and Testing Lead | Route Finder (`route_finder.py`)                  |
| Kristel Hernandez     | Documentation Lead       | Administrative Functions (`admin.py`)             |
| Jethneil Joem Calayan | Feature Programmer 1     | Path Finder (`path_finder.py`)                    |
| Romilton Sumawang     | Feature Programmer 2     | Fare Calculation (`fare.py`)                      |
| Jessamaine Tangoan    | Feature Programmer 3     | Ride Grouping and Transfers (`rides.py`)          |

---

## 4. Computed Fare Settings

| Setting            | Value              |
|--------------------|--------------------|
| Base Fare          | ₱15.00             |
| Base Distance      | 3 km               |
| Additional Fare    | ₱2.00 per extra km |
| Passenger Discount | 15%                |

---

## 5. Main Features

| # | Feature                    | Description                                                                 |
|---|----------------------------|-----------------------------------------------------------------------------|
| 1 | Find a Route               | Allows users to enter their origin and destination and view possible paths. |
| 2 | View All Stops             | Displays the available stops in the system.                                 |
| 3 | Admin Mode                 | Allows administrators to add and remove stops and route segments.           |
| 4 | Most Searched Destinations | Displays the five most frequently searched destinations.                    |
| 5 | Exit                       | Closes the application.                                                     |

---

## 6. Administrative Functions

The Admin Mode includes the following operations:

| Operation             | Description                                                            |
|-----------------------|------------------------------------------------------------------------|
| Add Stop              | Add new stops while checking for duplicate entries.                    |
| Remove Stop           | Remove existing stops and automatically remove connected route segments. |
| Add Route Segment     | Add one-way or two-way route segments.                                 |
| Distance Validation   | Validate route distances greater than 0 km with one decimal place.     |
| Remove Route Segment  | Remove existing route segments.                                        |
| Save Changes          | Save updated stop and route records to the corresponding CSV files.    |

---

## 7. Project Requirements Checklist

The following items should be checked against the final submitted version:

| #  | Requirement                                           | Status |
|----|-------------------------------------------------------|:------:|
| 1  | Main menu and program navigation                      | [x] |
| 2  | Load stops and route data from CSV files              | [x] |
| 3  | Find possible paths between an origin and destination | [x] |
| 4  | Display available stops                               | [x] |
| 5  | Calculate fares and passenger discounts               | [x] |
| 6  | Identify rides and transfers                          | [x] |
| 7  | Display the three recommended route options           | [x] |
| 8  | Save trip search history                              | [x] |
| 9  | Display the five most searched destinations           | [x] |
| 10 | Add and remove stops through Admin Mode               | [x] |
| 11 | Add and remove one-way and two-way route segments     | [x] |
| 12 | Validate user inputs and distances                    | [x] |
| 13 | Handle invalid inputs and missing data files          | [x] |

---

## 8. Technologies Used

| Technology               |
|--------------------------|
| Python 3                 |
| CSV file handling        |
| Python Standard Library  |
| GitHub                   |

---

## 9. How to Run

1. Clone or download the project repository.
2. Open the project folder in your terminal.
3. Make sure the `data` folder contains the required CSV files.
4. Run the application:

```
python3 main.py
```

---

## 10. Project Structure

```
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
├── data/
│   ├── stops.csv
│   ├── routes.csv
│   └── trip_history.csv
│
├── sample_outputs/
├── versions/
├── contribution_log.csv
└── version_log.txt
```

---

## 11. AI Use Disclosure

The group used AI-assisted tools, specifically ChatGPT (OpenAI) and Claude (Anthropic), as supporting tools during the development of PySakay. These tools assisted the members in understanding programming concepts, reviewing code, troubleshooting errors, improving program functionality, and preparing project documentation.

All group members are responsible for understanding, reviewing, testing, and verifying their respective contributions and the final program.

---

## 12. Demonstration Video

| Item         | Details |
|--------------|---------|
| YouTube Link |         |

The demonstration video presents the PySakay system, its main features, and the contributions of the group members.
