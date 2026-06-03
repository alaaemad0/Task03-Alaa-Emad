# ==========================
# AI Recommendation System
# DecodeLabs Project 3
# ==========================

# --------------------------
# Movie Dataset
# --------------------------
items = [
    {"name": "Interstellar", "tags": ["sci-fi", "space", "drama", "time", "adventure"]},
    {"name": "The Notebook", "tags": ["romance", "drama", "love"]},
    {"name": "Inception", "tags": ["sci-fi", "dream", "action", "thriller", "mind-bending"]},
    {"name": "The Conjuring", "tags": ["horror", "supernatural", "ghost", "thriller"]},
    {"name": "Avengers: Endgame", "tags": ["action", "superhero", "marvel", "adventure"]},
    {"name": "Titanic", "tags": ["romance", "drama", "historical", "tragedy"]},
    {"name": "The Matrix", "tags": ["sci-fi", "action", "simulation", "cyberpunk"]},
    {"name": "Joker", "tags": ["drama", "psychological", "crime", "dark"]},
    {"name": "Frozen", "tags": ["animation", "family", "fantasy", "music"]},
    {"name": "Toy Story", "tags": ["animation", "family", "comedy", "adventure"]},
    {"name": "The Dark Knight", "tags": ["action", "superhero", "crime", "thriller"]},
    {"name": "Spider-Man: No Way Home", "tags": ["action", "superhero", "marvel", "multiverse"]},
    {"name": "Doctor Strange", "tags": ["sci-fi", "magic", "marvel", "fantasy", "action"]},
    {"name": "A Quiet Place", "tags": ["horror", "thriller", "post-apocalyptic"]},
    {"name": "Get Out", "tags": ["horror", "thriller", "psychological"]},
    {"name": "La La Land", "tags": ["romance", "music", "drama", "musical"]},
    {"name": "Whiplash", "tags": ["drama", "music", "psychological"]},
    {"name": "Gladiator", "tags": ["action", "historical", "war", "drama"]},
    {"name": "The Revenant", "tags": ["adventure", "survival", "drama", "historical"]},
    {"name": "Shutter Island", "tags": ["thriller", "mystery", "psychological", "drama"]},
    {"name": "Fight Club", "tags": ["drama", "psychological", "thriller", "dark"]},
    {"name": "Harry Potter", "tags": ["fantasy", "magic", "adventure", "family"]},
    {"name": "The Lord of the Rings", "tags": ["fantasy", "adventure", "epic", "magic"]},
    {"name": "Deadpool", "tags": ["action", "comedy", "superhero", "marvel"]},
    {"name": "Jumanji", "tags": ["adventure", "comedy", "fantasy", "family"]},
    {"name": "Fast & Furious", "tags": ["action", "cars", "crime", "adventure"]},
    {"name": "John Wick", "tags": ["action", "crime", "thriller", "assassin"]},
]

# --------------------------
# Function: similarity score
# --------------------------
def calculate_score(user_prefs, item_tags):
    score = 0
    matched_tags = []

    for pref in user_prefs:
        if pref in item_tags:
            score += 1
            matched_tags.append(pref)

    return score, matched_tags

# --------------------------
# Welcome message
# --------------------------
print("\n🎯 Welcome to AI Recommendation System (DecodeLabs Project 3)")
print("Enter your interests separated by commas.")
print("Example: sci-fi, action, romance\n")

print("Available genres:")
print("- sci-fi, action, romance, horror, comedy, fantasy, drama, thriller")
print("- animation, superhero, crime, adventure, mystery, psychological\n")

# --------------------------
# User input
# --------------------------
user_input = input("Your interests: ")
user_preferences = [x.strip().lower() for x in user_input.split(",")]

# --------------------------
# Recommendation engine
# --------------------------
recommendations = []

for item in items:
    score, matched = calculate_score(user_preferences, item["tags"])

    if score > 0:
        recommendations.append({
            "name": item["name"],
            "score": score,
            "matched": matched
        })

# Sort by best match
recommendations.sort(key=lambda x: x["score"], reverse=True)

# --------------------------
# Output results
# --------------------------
print("\n🔮 Recommended Movies For You:\n")

if recommendations:
    for r in recommendations:
        print(f"🎬 {r['name']}")
        print(f"   ⭐ Match Score: {r['score']}")
        print(f"   🔗 Matched Interests: {', '.join(r['matched'])}")
        print()
else:
    print("No matches found. Try different interests!")