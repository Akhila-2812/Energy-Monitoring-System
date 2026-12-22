# Energy Monitoring System (Simulated)

## Project Overview
A Python-based simulation that calculates electrical power and energy consumption using voltage, current, power factor, and operating time.

## Objectives
- Understand the basic energy monitoring sensor flow.
- Calculate electrical power and energy.
- Test and validate the calculated results.

## Technologies Used
- Python
- Visual Studio Code
- PowerPoint

## Formulas
- Power (W) = Voltage × Current × Power Factor
- Energy (kWh) = Power × Time / 1000

## Sensor Flow
Voltage Sensor and Current Sensor → Signal Conditioning → ADC → Microcontroller → Power and Energy Calculation → Output Display.

## Test Results

| Test | Voltage | Current | Power Factor | Time | Power | Energy |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 230 V | 2 A | 0.9 | 1 h | 414 W | 0.414 kWh |
| 2 | 230 V | 1 A | 1.0 | 2 h | 230 W | 0.460 kWh |
| 3 | 230 V | 0 A | 0.9 | 1 h | 0 W | 0 kWh |

## Limitations
This is a software-based simulation. Physical sensors and hardware ADC were not implemented or tested.

## Conclusion
The program successfully calculated power and energy consumption for the simulated test cases.
