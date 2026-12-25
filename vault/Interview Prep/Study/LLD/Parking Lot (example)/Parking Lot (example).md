---
type: lld-mock
problem: Parking Lot
date: 2026-12-16
source: self-practice
timed: 60
tags: [lld, example]
---
# Parking Lot (example)

*Example of the format. Delete this folder when you start, or it counts as a mock in [[Targets]].*

## ✍️ In points

- **Timebox:** requirements **5** · entities as code **10** · enter / exit / status + **run** **15** · bill + history **10** · extras last

- **Entities:** `VehicleType` · `Vehicle(plate, type)` · `Spot(id, level, type, plate)` · `Ticket(plate, spot, times, amount)` · `ParkingLot`

- **Data structures**
	- `free[type]` = deque of spot ids → **O(1)** enter
	- `active[plate]` = open ticket → **O(1)** exit

- **Concurrency:** lock around "check free + take spot" → no double booking

- **Extend:** new vehicle type = 1 enum value + spots + rate

```mermaid
classDiagram
    ParkingLot --> "*" Spot
    ParkingLot --> "*" Ticket
    Spot --> VehicleType
    Vehicle --> VehicleType
```
