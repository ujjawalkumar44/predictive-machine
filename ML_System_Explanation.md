# Predictive Maintenance System - Machine Learning Overview

This document outlines the Machine Learning (ML) architecture implemented within the Predictive Maintenance System. It is designed to provide management and stakeholders with a clear understanding of how the system predicts potential machine breakdowns.

## 1. Objective of the ML Model
The primary goal of the machine learning model is to predict the **probability of a machine breaking down** before it actually happens. By identifying high-risk machines early, maintenance teams can take proactive measures, reducing unplanned downtime and saving costs.

## 2. Algorithm Used
The system utilizes a **Random Forest Classifier**.
* **What it is:** Random Forest is an advanced ensemble learning algorithm that creates multiple "decision trees" (in our case, 100 distinct trees). Each tree analyzes the data and makes a prediction. The final prediction is determined by a majority vote across all trees.
* **Why we chose it:** It is highly accurate, robust against overfitting, and can handle complex interactions between different machine metrics without requiring extensive manual tuning.

## 3. Data & Features
To make accurate predictions, the model continuously learns from historical and live machine data. The key metrics (features) fed into the model include:
* **Total Running Hrs:** The overall operational time of the equipment.
* **Progressive Work Hours & Breakdown Hrs:** The ratio of how long a machine has worked versus how long it has been in a broken state.
* **Progressive Maintenance Hrs:** The total hours spent on maintaining the machine.
* **Availability & Utilization %:** Metrics indicating how often the machine was available for use and how intensively it was used.
* **Life Completed (in Yrs):** The age of the equipment.

**Target Variable:**
The model learns to associate the above metrics with the machine's true **Working Status** (specifically identifying patterns that lead to a `BREAKDOWN` status).

## 4. How the Model Operates in Production
1. **Training Phase:** The model ingests the historical dataset (`machine_data.xlsx`). It performs an 80/20 train-test split (80% of data used to learn patterns, 20% to validate accuracy).
2. **Prediction Phase:** Once deployed in the dashboard, the model evaluates real-time metrics of each machine and outputs a **Breakdown Probability %**.
3. **Actionable Insights:** Machines with a high breakdown probability are clearly displayed and prioritized in the system, directing maintenance staff to inspect them immediately.

## 5. Business Impact
* **Shift from Reactive to Predictive:** We no longer wait for a machine to fail to service it.
* **Resource Optimization:** Maintenance personnel are directed to machines that actually need attention, rather than performing unnecessary routine checks on healthy machines.
* **Reduced Downtime:** Early intervention prevents catastrophic failures, saving both time and financial resources.
