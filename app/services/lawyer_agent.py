# Dummy lawyer dataset
LAWYERS = [
    {
        "name": "Adv. Ramesh Kumar",
        "domain": "Employment Law",
        "location": "Hyderabad",
        "rating": 4.6,
        "experience": 8
    },
    {
        "name": "Adv. Sneha Verma",
        "domain": "Employment Law",
        "location": "Bangalore",
        "rating": 4.8,
        "experience": 10
    },
    {
        "name": "Adv. Amit Shah",
        "domain": "Property Law",
        "location": "Hyderabad",
        "rating": 4.5,
        "experience": 12
    }
]


def recommend_lawyers(legal_domain: str, user_location: str):
    filtered = [
        lawyer for lawyer in LAWYERS
        if lawyer["domain"] == legal_domain
        and lawyer["location"] == user_location
    ]

    filtered.sort(key=lambda x: x["rating"], reverse=True)
    return filtered[:2]
