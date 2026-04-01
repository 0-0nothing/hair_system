import json

content = {
  "qualities": ["Density", "Shine", "Strong roots"],
  "problems": ["Hair fall", "Dandruff", "Frizz"],
  "mistakes": ["Rough towel use", "Poor diet", "Over-styling"],
  "care": ["Protein intake", "Oil massage", "Clean scalp"]
}

with open("data/content.json", "w") as f:
    json.dump(content, f, indent=2)

print("content.json written successfully")
