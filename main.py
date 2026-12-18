"""Project 3: AI Recommendation Logic - simple rule-based recommender."""

ITEMS = [
    {"name": "Python for Beginners", "category": "Programming", "tags": ["python", "coding", "technology", "software"], "description": "Learn Python programming from the basics."},
    {"name": "Machine Learning Basics", "category": "Artificial Intelligence", "tags": ["ai", "machine learning", "technology", "data", "python"], "description": "Understand how computers learn patterns from data."},
    {"name": "Data Analysis with Pandas", "category": "Data Science", "tags": ["data", "analysis", "python", "statistics"], "description": "Explore, clean, and analyze datasets."},
    {"name": "Web Development Starter", "category": "Programming", "tags": ["web", "html", "css", "javascript", "coding"], "description": "Build your first websites."},
    {"name": "Football Highlights", "category": "Sports", "tags": ["football", "sports", "games"], "description": "Explore football news and match highlights."},
    {"name": "Fitness at Home", "category": "Fitness", "tags": ["fitness", "health", "exercise", "sports"], "description": "Discover simple home fitness ideas."},
    {"name": "Photography Fundamentals", "category": "Creative", "tags": ["photography", "art", "creative", "design"], "description": "Learn composition, lighting, and camera basics."},
    {"name": "Graphic Design Basics", "category": "Creative", "tags": ["design", "art", "creative", "technology"], "description": "Explore visual design and creative layouts."},
    {"name": "Personal Finance Essentials", "category": "Finance", "tags": ["finance", "money", "planning", "business"], "description": "Learn basic budgeting concepts."},
    {"name": "Business and Entrepreneurship", "category": "Business", "tags": ["business", "entrepreneurship", "planning"], "description": "Explore business ideas and planning."}
]


def get_recommendations(interests, limit=5):
    """Score catalogue items based on matching tags and categories."""
    results = []
    for item in ITEMS:
        terms = [tag.lower() for tag in item["tags"]]
        terms.append(item["category"].lower())
        score = 0
        matched = []
        for interest in interests:
            if interest in terms:
                score += 2
                matched.append(interest)
            elif any(interest in term or term in interest for term in terms):
                score += 1
                matched.append(interest)
        if score:
            results.append((score, item, matched))
    results.sort(key=lambda row: row[0], reverse=True)
    return results[:limit]


def main():
    print("=" * 55)
    print("             AI RECOMMENDATION SYSTEM")
    print("=" * 55)
    print("Enter interests separated by commas.")
    print("Examples: python, AI, data, sports, fitness, design")

    while True:
        answer = input("\nYour interests (or 'exit' to quit): ").strip().lower()
        if answer in ["exit", "quit", "bye"]:
            print("Thanks for using the recommendation system. Goodbye!")
            break

        interests = [part.strip() for part in answer.split(",") if part.strip()]
        if not interests:
            print("Please enter at least one interest.")
            continue

        recommendations = get_recommendations(interests)
        print("\nRecommended items:")
        print("-" * 55)
        if not recommendations:
            print("No matches found. Try Python, AI, sports, data, or design.")
        else:
            for number, (score, item, matched) in enumerate(recommendations, 1):
                print(f"{number}. {item['name']} ({item['category']})")
                print(f"   Why recommended: matched {', '.join(matched)}")
                print(f"   About: {item['description']}")
                print(f"   Match score: {score}\n")
        print("-" * 55)


if __name__ == "__main__":
    main()
