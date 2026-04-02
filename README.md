<div align="center">
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,100:58a6ff&height=160&section=header&text=Blackjack%20AI%20Engine&fontSize=40&fontColor=ffffff" />
</div>

# 🃏 Blackjack AI — Decision Engine

> A Python-based AI that plays Blackjack using optimal rule-based strategy

## 🧠 What it does
- Plays Blackjack autonomously (Hit or Stand decisions to reach 21)
- Implements rule-based decision logic evaluating card probabilities
- Simulates hundreds of game rounds to benchmark and refine AI win rate
- Demonstrates algorithmic thinking and foundational AI concepts

## 🛠️ Tech Stack
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## 📁 Project Structure
```
blackjack-ai-engine/
├── blackjack.py       # Core game engine and AI logic
└── README.md
```

## 🚀 How to Run
```bash
python blackjack.py
```

## 📊 Sample Output
```
--- Simulation Results (500 rounds) ---
AI Wins  : 214  (42.8%)
Dealer Wins: 231  (46.2%)
Draws    : 55   (11.0%)
```

## 📌 Key Logic
The AI follows a basic strategy decision table:
- **Hard totals**: Hit if hand value < 17, Stand if ≥ 17
- **Soft totals**: Hit on soft 17 or less
- **Dealer upcard awareness**: Adjust strategy based on dealer's visible card

---

<div align="center">
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:58a6ff,100:0d1117&height=80&section=footer" />
</div>
