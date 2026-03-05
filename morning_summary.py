#!/usr/bin/env python3
"""
📊 MORNING BOT ARMY SUMMARY
Sends Graham a summary at 8 AM of all bots
"""

import os
import json
from datetime import datetime
from pathlib import Path

# Paths
BOTS_DIR = Path("/Users/g0atface/clawd/bots")
DATA_DIR = BOTS_DIR

def get_bot_status(bot_name: str) -> dict:
    """Get status of a specific bot"""
    status = {
        "name": bot_name,
        "exists": False,
        "files": [],
        "status": "Not found",
        "last_action": "Never"
    }
    
    bot_path = BOTS_DIR / bot_name
    if bot_path.exists():
        status["exists"] = True
        status["files"] = [f.name for f in bot_path.iterdir() if f.is_file()]
        
        # Check for status files
        if (bot_path / "data" / "progress.json").exists():
            status["last_action"] = "Active"
        
        # Check for README
        if (bot_path / "README.md").exists():
            with open(bot_path / "README.md") as f:
                first_line = f.readline().strip()
                status["status"] = first_line.replace("# ", "").replace("**", "")
    
    return status

def generate_summary() -> str:
    """Generate the morning summary"""
    now = datetime.now().strftime("%A, %B %d at %I:%M %p")
    
    bots = [
        "guitar",
        "producer", 
        "shorts-megastructures",
        "app-builder",
        "polymarket-bot",
        "youtube-growth",
        "tiktok",
        "social",
        "trainer",
        "investor"
    ]
    
    summary = f"""
🌅 GOOD MORNING, GRAHAM!
=========================
Generated: {now}

🤖 BOT ARMY STATUS
==================

"""
    
    for bot in bots:
        status = get_bot_status(bot)
        emoji = "✅" if status["exists"] else "❌"
        
        summary += f"""
{emoji} {bot.upper().replace('-', ' ')}
   Status: {status.get('status', 'Unknown')}
   Last Action: {status['last_action']}
"""
    
    # Add overall stats
    summary += """
📈 QUICK STATS
==============
"""
    
    # Guitar stats
    guitar_data = BOTS_DIR / "guitar" / "data" / "progress.json"
    if guitar_data.exists():
        with open(guitar_data) as f:
            data = json.load(f)
        summary += f"   🎸 Guitar Practice: {data.get('total_minutes', 0)} min total\n"
    else:
        summary += "   🎸 Guitar Practice: Not started\n"
    
    # Producer stats
    producer_data = BOTS_DIR / "producer" / "data"
    if producer_data.exists():
        summary += f"   🎵 Producer: Ready for Spotify tracking\n"
    
    # PolyMarket status
    poly_data = BOTS_DIR / "polymarket-bot" / "data"
    if poly_data.exists():
        summary += "   🦁 PolyMarket: Learning mode active\n"
    
    summary += """
🎯 TODAY'S PRIORITIES
=====================
"""
    
    today = datetime.now().strftime("%A")
    
    priorities = {
        "Monday": "• Guitar: Chords focus\n• Producer: Playlist pitching\n• PolyMarket: Test flash crash strategy",
        "Tuesday": "• Guitar: Picking technique\n• Producer: Social posts\n• PolyMarket: Review learning",
        "Wednesday": "• Guitar: Strumming\n• Producer: Content creation\n• PolyMarket: Backtest results",
        "Thursday": "• Guitar: Speed building\n• Producer: Engagement\n• PolyMarket: Adjust strategies",
        "Friday": "• Guitar: Full song practice\n• Producer: Release day!\n• PolyMarket: Weekly review",
        "Saturday": "• Guitar: Deftones\n• Producer: Metrics review\n• PolyMarket: Strategy optimization",
        "Sunday": "• Guitar: Rest day\n• Producer: Planning\n• PolyMarket: Research"
    }
    
    summary += priorities.get(today, priorities["Monday"])
    
    summary += """

🚀 QUICK COMMANDS
================
"""
    
    summary += f"""
   # Today's guitar routine
   cd {BOTS_DIR}/guitar && python3 guitar-bot.py --today
   
   # Producer dashboard
   cd {BOTS_DIR}/producer && python3 producer-bot.py --today
   
   # PolyMarket test trade
   cd {BOTS_DIR}/polymarket-bot && python3 polymarket-genius.py --test
   
   # Social calendar
   cd {BOTS_DIR}/producer && python3 social_poster.py --calendar

---
🤖 Your Bot Army is standing by!
"""
    
    return summary

def main():
    """Main entry point"""
    summary = generate_summary()
    print(summary)
    
    # Save to file
    today = datetime.now().strftime("%Y-%m-%d")
    summary_file = BOTS_DIR / "logs" / f"morning_summary_{today}.txt"
    with open(summary_file, "w") as f:
        f.write(summary)
    
    print(f"\n📁 Summary saved to: {summary_file}")
    
    return summary

if __name__ == "__main__":
    main()
