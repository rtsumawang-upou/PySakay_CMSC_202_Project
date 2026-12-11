"""
PySakay - Para Po! Jeepney Route Finder
CMSC 202 - Group 12

Network and CSV data-loading functions.
"""

import csv
import os


# ============================================================
# DEFAULT DATA
# Used only if stops.csv or routes.csv is missing.
# ============================================================

DEFAULT_STOPS = [
    "Rizal Public Market",
    "FPIP Gate Entrance",
    "S&M Mall",
    "Bagumbayan Central Terminal",
    "Tandang Sora / Demetria Reynado Intersection",
    "Philand Drive",
    "St. James College",
    "Bonifacio East Central School",
    "Waltermore Mart",
    "Bonifacio Bay Mall",
    "Olivarez Plaza",
    "UPLB Main Gate",
    "Raymundo Gate",
    "Monterey Hills",
    "MSH Academy",
    "Ayala Malls Feliz",
    "University of San Carlos - Aguinaldo Campus",
    "Gaisano Country Mall",
    "Aguinaldo Business Park"
]


DEFAULT_ROUTES = [
    # --------------------------------------------------------
    # Rizal Route - bidirectional
    # --------------------------------------------------------
    [
        "Rizal Route",
        "Rizal Public Market",
        "FPIP Gate Entrance",
        2.8
    ],
    [
        "Rizal Route",
        "FPIP Gate Entrance",
        "S&M Mall",
        8.0
    ],
    [
        "Rizal Route",
        "S&M Mall",
        "Bagumbayan Central Terminal",
        1.5
    ],
    [
        "Rizal Route",
        "Bagumbayan Central Terminal",
        "S&M Mall",
        1.5
    ],
    [
        "Rizal Route",
        "S&M Mall",
        "FPIP Gate Entrance",
        8.0
    ],
    [
        "Rizal Route",
        "FPIP Gate Entrance",
        "Rizal Public Market",
        2.8
    ],

    # --------------------------------------------------------
    # Mabini Route - bidirectional
    # --------------------------------------------------------
    [
        "Mabini Route",
        "Tandang Sora / Demetria Reynado Intersection",
        "Philand Drive",
        3.4
    ],
    [
        "Mabini Route",
        "Philand Drive",
        "St. James College",
        2.5
    ],
    [
