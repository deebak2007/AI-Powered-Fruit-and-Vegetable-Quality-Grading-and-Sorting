# Working principle
1. Place tomato on conveyor.
2. NEMA 17 moves the belt through the TB6600.
3. Two cameras capture the tomato at the inspection station.
4. YOLOv8 predicts Grade A, B, or C.
5. Planned: send grade to ESP32 and associate it with the tomato's conveyor position.
6. Planned: Grade A continues straight; Grade B is diverted at gate 1; Grade C at gate 2.

Steps 1–4 describe the demonstrated mechanical and AI stages. Steps 5–6 are future integration, not completed functionality.
