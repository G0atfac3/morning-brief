# Morning Brief

AI-powered daily news digest. Aggregates from multiple sources, summarizes with AI, delivers to your phone/email.

## What It Does

- Fetches news from RSS feeds
- Summarizes with AI (GPT/Claude)
- Formats for reading
- Sends via WhatsApp/Email/Telegram

## Setup

```bash
export OPENAI_API_KEY="your_key"
export TELEGRAM_BOT_TOKEN="your_token"
# Or use WhatsApp/Twilio
```

## Usage

```bash
python morning_brief.py --send
# Runs daily via cron
```

## Features

- Custom RSS sources
- Multiple output channels
- Summary length control
- Keyword filtering
