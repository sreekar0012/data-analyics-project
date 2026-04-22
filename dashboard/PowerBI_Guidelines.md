# Power BI Dashboard: Smart Insights System (Andhra Pradesh)

## Overview
This document outlines the architecture, layout, and instructions for creating the internship-level Power BI Dashboard for Phase 6 of the project.

## Step 1: Data Import
1. Open Power BI Desktop.
2. Click **Get Data** -> **Text/CSV**.
3. Point to: `data/processed/cleaned_accident_data.csv`.
4. Click **Load**. (The schema and columns have already been cleaned by our python scripts!).

## Step 2: Dashboard Canvas Layout Strategy
For a premium Codec Technologies aesthetic, apply a dark theme or a highly readable professional light theme. 
- **Aspect Ratio**: 16:9
- **Color Palette**: Dark Blue, Teals, and Orange (for Highlighting Danger/Severity)

## Step 3: Top Navigation & Filters (Slicers)
Place standard Dropdown Slicers at the top of the canvas:
- `State Name` / `City Name` (Hierarchical dropdown)
- `Year`
- `Weather Conditions`
- `Severity Score` (Slider)

## Step 4: KPI Cards (Top Row)
Add 4 **Card** Visuals to the top row below filters. Drag the respective fields and select the Aggregation type:
- **Total Accidents**: Count of `Accident_ID` (or `City Name`).
- **Total Fatalities**: Sum of `Number of Fatalities`.
- **Total Casualties**: Sum of `Number of Casualties`.
- **Avg Vehicles Involved**: Average of `Number of Vehicles Involved`.

## Step 5: Principal Visualizations (Core Body)

### 1. City-wise Accidents (Bar Chart)
- **Visual**: Clustered Bar Chart
- **Y-Axis**: `City Name`
- **X-Axis**: Count of `Accident Severity`
- **Insight**: Highlights top accident-prone cities in the selected state.

### 2. Yearly Trends (Line Chart)
- **Visual**: Line Chart
- **X-Axis**: `Year`
- **Y-Axis**: Sum of `Number of Fatalities` AND Sum of `Number of Casualties`
- **Insight**: Displays how injuries and deaths are scaling over the years.

### 3. Vehicle Type Distribution (Pie/Donut Chart)
- **Visual**: Donut Chart
- **Legend**: `Vehicle Type Involved`
- **Values**: Count of `Vehicle Type Involved`
- **Insight**: Visualizes which vehicles contribute most to accidents.

### 4. Severity by Time of Day (Matrix/Heatmap or Stacked Column)
- **Visual**: 100% Stacked Column Chart
- **X-Axis**: `Time_Category`
- **Legend**: `Accident Severity`
- **Y-Axis**: Count
- **Insight**: Shows whether severe accidents are more likely at Night or Morning.

## Step 6: DAX Measures (Optional/Advanced)
To show true internship quality, implement these DAX Formulas:
```dax
Fatality Rate % = DIVIDE(SUM(accident_data[Number of Fatalities]), COUNTROWS(accident_data))

% Severe Accidents = 
DIVIDE(
    CALCULATE(COUNTROWS(accident_data), accident_data[Severity_Score] >= 3),
    COUNTROWS(accident_data)
)
```

## Step 7: Final Polish
- Ensure all charts have clean, descriptive titles.
- Remove unnecessary X/Y axis labels if the data labels on bars are visible.
- Add an Image/Logo of "Smart Transport Analytics" or "Codec Technologies" to the top right.
