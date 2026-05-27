# 🧠 MEMORY PUZZLE GAME

A classic memory matching game where players test their memory by matching pairs of cards within a time limit. Built with Python's tkinter library.

## 🎮 Game Overview

Memory Puzzle Game is a fun and challenging card-matching game that tests your memory skills. The game presents a grid of facedown cards, each hiding a symbol. Your goal is to find all matching pairs before time runs out!

## ✨ Features

- **4x4 Grid Layout** - 16 cards (8 matching pairs)
- **60-Second Time Limit** - Race against the clock
- **Dynamic Scoring System** - Earn points for matches + time bonus
- **Visual Feedback** - Color-coded cards, animations, and status indicators
- **User-Friendly Interface** - Clean design with emoji icons
- **Game Statistics** - Track matches, score, and remaining time
- **Restart Option** - Start a new game anytime
- **Victory/Game Over Screens** - Clear game state feedback

## 🎯 How to Play

1. **Start the game** - All cards are facedown
2. **Click on any card** to flip it and reveal the symbol
3. **Click on a second card** to find its match
4. **Match pairs** - If symbols match, cards remain face-up
5. **Wrong matches** - Cards flip back after 1 second
6. **Complete all 8 pairs** before time runs out
7. **Score points** - Each match gives 100 points + remaining time bonus

### Scoring System
- **100 points** per matched pair
- **10 points** for each remaining second
- **Maximum possible score**: 800 + (60 × 10) = 1,400 points

## 🖥️ System Requirements

- **Python Version**: 3.x (Tested on Python 3.14)
- **Operating System**: Windows, macOS, Linux
- **No External Libraries** - Uses only built-in Python modules

## 📦 Installation

### Step 1: Check Python Installation

```bash
python --version

📊 Game Interface
┌─────────────────────────────────────────┐
│         🧠 MEMORY PUZZLE GAME 🧠       │
├─────────────────────────────────────────┤
│⏱️Time: 45 🏆 Score: 350 ✓ Matches: 3/8 │
├─────────────────────────────────────────┤
│  ┌───┐ ┌───┐ ┌───┐ ┌───┐                │
│  │ ? │ │ ? │ │ ? │ │ ? │                │
│  └───┘ └───┘ └───┘ └───┘                │
│  ┌───┐ ┌───┐ ┌───┐ ┌───┐                │
│  │ ? │ │ ? │ │ ? │ │ ? │                │
│  └───┘ └───┘ └───┘ └───┘                │
│  ┌───┐ ┌───┐ ┌───┐ ┌───┐                │
│  │ ? │ │ ? │ │ ? │ │ ? │                │
│  └───┘ └───┘ └───┘ └───┘                │
│  ┌───┐ ┌───┐ ┌───┐ ┌───┐                │ 
│  │ ? │ │ ? │ │ ? │ │ ? │                │
│  └───┘ └───┘ └───┘ └───┘                │
├─────────────────────────────────────────┤
│ [🔄 New Game]        [❌ Quit]         │
└─────────────────────────────────────────┘

