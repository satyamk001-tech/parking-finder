# 🚗 Smart Parking Finder

A web application that assists users in finding parking spaces on a map.
The application was created using **Python (Flask)** and **Leaflet.js**, showcasing how a practical problem can be solved in a simple and scalable manner.

---

## 📌 Problem Statement

It is challenging to locate parking space in cities such as Chandigarh because of:

* ⏳ Wasted time while searching for parking
* 🚦 Increased traffic
* ⛽ Wasted fuel
* 😤 Frustrated users

---

## 💡 Solution

Smart Parking Finder offers:

* 🗺️ Visual representation of parking spaces on a map
* 🟢 Status of parking spaces (Available / Full)
* 📍 Interactive mapping based on location

---

## ⚙️ Tech Stack

* **Backend Framework:** Python (Flask)
* **Frontend Framework:** HTML, CSS, JavaScript
* **Map Library:** Leaflet.js
* **Map Provider:** OpenStreetMap
* **Data Type:** JSON

---

## 🔌 API Used

* **Flask API Endpoint:** `/data`
  * Fetches data in JSON format
* **OpenStreetMap Tiles** (used in displaying the map)
* **Leaflet.js** (for interacting with the map)

---

## 🧠 How It Works

1. User accesses the web application
2. Map initializes with Chandigarh as its center
3. Frontend initiates request to Flask API (`/data`)
4. Backend fetches parking information from JSON file
5. Information is forwarded to the frontend
6. Map displays parking spots with the help of markers
   * 🟢 Green – Available
   * 🔴 Red – Full

---

## 🔄 Data Flow

User -> Frontend -> Flask API -> JSON File -> Frontend -> Map Presentation

---

## 🌍 Real-World Implications

* ⏱ Time-saving
* 🚗 Traffic reduction
* ⛽ Fuel conservation
* 📍 Increased convenience for users

---

## 🚀 Key Features

* Interactive map interface
* Visual representation of parking availability
* User location identification
* Marker clicks with additional information

---

## 📁 Directory Layout

```
parking-finder/
│── app.py
│── templates/
│    └── index.html
│── static/
│    └── style.css
│── data/
│    └── parking.json
```

---

## 🔮 Potential Enhancements

* 📡 Live updates of parking spots
* 🗄️ Databases support (SQLite / MySQL)
* 📱 Mobile application development
* 💳 Booking and payments service
* 🌐 Nearest parking spot detection via GPS

---

## 📊 Author Activity & Contribution Overview

<div align="center">
  <img src="https://raw.githubusercontent.com/satyamk001-tech/satyamk001-tech/main/assets/activity-overview.svg" alt="Satyam Kumar Activity Overview" width="95%" />
</div>

<br/>

<div align="center">
  <a href="https://github.com/satyamk001-tech">
    <img src="https://github-readme-stats.vercel.app/api?username=satyamk001-tech&show_icons=true&theme=tokyonight&hide_border=true&count_private=true" alt="Satyam Kumar's GitHub Stats" height="175" />
  </a>
  <a href="https://github.com/satyamk001-tech">
    <img src="https://github-readme-streak-stats.herokuapp.com/?user=satyamk001-tech&theme=tokyonight&hide_border=true" alt="Satyam Kumar's Streak Stats" height="175" />
  </a>
</div>
