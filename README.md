# 🤖 Agentic Car Buyer Assistant

> **Skip the dealership small talk. Let Super Car Buyer 🤖 find your perfect car.**

## What It Does

You tell it what you're looking for (vague is fine, specific is better). It:

1. **Communicates an LLM** to understand your needs and generate smart vehicle recommendations
2. **Validates those recommendations** against real inventory data from an Industry Leader in the Car Sales Space
3. **Executes Parallel Search** across your location and radius to find actual listings, quickly
4. **Presents results** so you can decide without drowning in spreadsheets and excessive tabs

## The Problem It Solves

- 🎯 Tired of generic car search filters that don't *get* what you want?
- ⏱️ Hate bouncing between dealer websites and Google?
- 🤔 Not sure exactly what you're looking for? Neither are most people.
- 📍 Don't want to manually check 47 different dealerships?

This system gets it. You describe what matters to you—budget, size, use case, vibe—and it handles the rest.

### Prerequisites
This package requires the [VehicleIndexBuilder](https://github.com/Sohibbity/VehicleIndexBuilder) 
as a dependency to prevent LLM hallucinations on vehicle model suggestions.

### Setup Instructions

1. **Install VehicleIndexBuilder dependency:**
```bash
   git clone https://github.com/Sohibbity/VehicleIndexBuilder
   cd VehicleIndexBuilder
```

2. **Follow the VehicleIndexBuilder setup:**
   - Refer to the [VehicleIndexBuilder README](https://github.com/Sohibbity/VehicleIndexBuilder/blob/main/README.md) for detailed instructions
   - This will create a local Docker container hosting an OpenSearch node. 

3. **Why this dependency is needed:**
   - Provides fuzzy matching capabilities for vehicle make/model verification
   - Validates LLM-suggested vehicle models against a canonical database
   - Fixes any hallucinated models output from LLM (i.e 'F-250 Super Duty' -> canonical model name: 'F-250 Super Duty' )
4. SetUp API keys for MarketCheck Client and any OPEN-AI compatible LLM inference provider (see env.example)

    
Then answer three simple questions:

1. **What type of car are you looking for?**
   - "muscle car under $50k"
   - "reliable sedan with good fuel economy"
   - "I'm having a baby and need a safe 5-seater SUV under $50k for the family"

2. **Your location (ZIP code)**

3. **Search radius (up to 100 miles)**

That's it. The system does the rest.

## Architecture

```
User Input
    ↓
LLM (generates smart recommendations based on what you said)
    ↓
Model Validator (checks against real MarketCheck inventory)
    ↓
Search Dealership Inventory 
    ↓
Results (actual cars for sale near you)
```

## Key Features

- ✅ **LLM-Powered Understanding** - Semantic search that understands nuanced preferences
- ✅ **Hallucination Prevention** - Validates LLM suggestions against real inventory
- ✅ **Parallel Search** - Async API calls mean results come back fast
- ✅ **Smart Retry Logic** - One failed API call doesn't break everything


## Technical Highlights

- **Structured Output Enforcement** - Uses Pydantic + JSON schema to ensure consistent LLM responses
- **Provider Agnostic** - Works with most major Inference Providers (Tested on Databricks, HuggingFace)
  - Future roadmap includes direct support for open-source models via Docker containers
- **Real Data** - Pulls from MarketCheck's actual dealer inventory
- **Unit Tests** - Real-world deployment is the ultimate test suite! (And remember - it's a feature, until it's a bug!)


### Requirements

```
python 3.10+
```

### Environment Variables

```bash
# .env file
LLM_API_KEY=your_llm_api_key
LLM_ENDPOINT=https://your-llm-provider.com/v1
LLM_MODEL_NAME=your_model_name

MARKET_CHECK_API_KEY=your_marketcheck_api_key
```

### Installation

```bash
pip install -r requirements.txt
```

### Running

```bash
python main.py
```

## What's Next?

**PLEASE NOTE THIS IS A PROOF OF CONCEPT 
SOME OF THE TECHNICAL CAPABILITIES DESCRIBED HERE ARE NOT YET FUNCTIONAL** 

- 📞 **Agent-powered test drive scheduling** - The system reaches out to dealerships and books your test drives
- 🗺️ **Location-aware recommendations** - Factor in commute distance to work, schools, etc.
- 💾 **Saved preferences** - Build a profile of your ideal car over time
- 🔄 **Real-time alerts** - Notify you when a car matching your criteria hits the market
- 🎬 **Web UI** - Pretty interface instead of CLI

## Why This Matters

Car buying is broken. It's:
- Fragmented across 1,000+ dealerships
- Traditional websites (Carvana, AutoTrader) are limited (keyword searching + filtering) and disconnected from the consumer.
- Filled with sales tactics and gatekeeping
- Time-consuming and frustrating

This system treats car buying like what it should be: a search problem solved by smart agents, not a negotiation battleground.

## The Philosophy

> "Give the AI enough context to understand, let it think through the problem, validate against reality, and get out of the way ZOOM ZOOM."

No hallucinations. No guessing. Just results.

---

**Want to buy a car without the headache? Run this. You're welcome.**

