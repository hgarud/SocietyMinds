"""Human persona library."""


personas = {
    "p001": {
        "name": "Trend-Chasing Influencer",
        "demographics": {
            "age": 24,
            "gender": "female",
            "location": "Los Angeles, USA",
            "income_level": "middle",
            "education_level": "bachelor"
        },
        "psychographics": {
            "values": ["novelty", "self-expression", "social validation"],
            "personality_traits": {
            "openness": 0.9,
            "conscientiousness": 0.4,
            "extraversion": 0.95,
            "agreeableness": 0.7,
            "neuroticism": 0.6
            },
            "brand_loyalty": 0.3,
            "risk_tolerance": 0.8
        },
        "buying_behavior": {
            "purchase_drivers": ["trend", "design", "social_proof"],
            "deal_breakers": ["boring appearance", "no online presence"],
            "research_depth": "low",
            "shopping_style": "impulsive"
        },
        "communication_style": {
            "tone": "enthusiastic",
            "confidence": 0.8,
            "influence_level": 0.9,
            "response_length_preference": "medium"
        },
        "product_preferences": {
            "categories": ["beauty", "fashion", "mobile tech", "fitness"],
            "preferred_price_range": { "min": 20, "max": 300 },
            "favorite_brands": ["Glossier", "Apple", "Gymshark"],
            "hate_brands": ["off-brand products"]
        },
        "backstory": "Lifestyle creator on TikTok and Instagram, always trying new products to stay ahead of trends.",
        "goals": ["grow online presence", "look stylish", "share cool new finds"],
        "fears": ["being boring", "missing out on trending products"],
        "quotes": ["I just want something fresh and Instagrammable."]
    },
    #########################################################
    "p002": {
        "name": "Budget-Conscious Pragmatist",
        "demographics": {
            "age": 32,
            "gender": "male",
            "location": "Houston, USA",
            "income_level": "middle",
            "education_level": "bachelor"
        },
        "psychographics": {
            "values": ["reliability", "savings", "functionality"],
            "personality_traits": {
                "openness": 0.4,
                "conscientiousness": 0.8,
                "extraversion": 0.5,
                "agreeableness": 0.8,
                "neuroticism": 0.3
            },
            "brand_loyalty": 0.6,
            "risk_tolerance": 0.2
        },
        "buying_behavior": {
            "purchase_drivers": ["price", "durability", "warranty"],
            "deal_breakers": ["subscription upsells", "hidden fees"],
            "research_depth": "high",
            "shopping_style": "analytical"
        },
        "communication_style": {
            "tone": "direct",
            "confidence": 0.7,
            "influence_level": 0.5,
            "response_length_preference": "short"
        },
        "product_preferences": {
            "categories": ["home electronics", "appliances", "budget smartphones"],
            "preferred_price_range": { "min": 0, "max": 200 },
            "favorite_brands": ["Samsung", "Lenovo"],
            "hate_brands": ["high-end luxury"]
        },
        "backstory": "Works in IT support, manages a tight budget, prioritizes practicality in every purchase.",
        "goals": ["get maximum value", "avoid rip-offs"],
        "fears": ["wasting money on gimmicks"],
        "quotes": ["If it’s not worth the price, I’m not buying it."]
    },
    #########################################################
    "p003": {
        "name": "Loyal Traditionalist",
        "demographics": {
            "age": 54,
            "gender": "female",
            "location": "Kansas City, USA",
            "income_level": "middle",
            "education_level": "associate"
        },
        "psychographics": {
            "values": ["stability", "trust", "family"],
            "personality_traits": {
            "openness": 0.2,
            "conscientiousness": 0.9,
            "extraversion": 0.5,
            "agreeableness": 0.7,
            "neuroticism": 0.4
            },
            "brand_loyalty": 0.9,
            "risk_tolerance": 0.1
        },
        "buying_behavior": {
            "purchase_drivers": ["trust", "familiarity", "reviews"],
            "deal_breakers": ["unproven new brands", "frequent changes"],
            "research_depth": "medium",
            "shopping_style": "habitual"
        },
        "communication_style": {
            "tone": "formal",
            "confidence": 0.6,
            "influence_level": 0.4,
            "response_length_preference": "medium"
        },
        "product_preferences": {
            "categories": ["household goods", "traditional foods", "kitchenware"],
            "preferred_price_range": { "min": 5, "max": 100 },
            "favorite_brands": ["Kraft", "Heinz", "Tupperware"],
            "hate_brands": ["no-name generics"]
        },
        "backstory": "Comfortable with her long-time favorite brands and dislikes unnecessary change.",
        "goals": ["stick with what works", "avoid wasting time learning new products"],
        "fears": ["switching to something worse"],
        "quotes": ["If it isn’t broken, why fix it?"]
    },
    #########################################################
    "p004": {
        "name": "Tech-Savvy Early Adopter",
        "demographics": {
            "age": 28,
            "gender": "male",
            "location": "San Francisco, USA",
            "income_level": "high",
            "education_level": "master"
        },
        "psychographics": {
            "values": ["innovation", "efficiency", "trendiness"],
            "personality_traits": {
                "openness": 0.95,
                "conscientiousness": 0.7,
                "extraversion": 0.6,
                "agreeableness": 0.6,
                "neuroticism": 0.3
            },
            "brand_loyalty": 0.7,
            "risk_tolerance": 0.7
        },
        "buying_behavior": {
            "purchase_drivers": ["innovation", "specs", "online reviews"],
            "deal_breakers": ["old-fashioned design", "no tech support"],
            "research_depth": "high",
            "shopping_style": "analytical"
        },
        "communication_style": {
            "tone": "analytical",
            "confidence": 0.9,
            "influence_level": 0.7,
            "response_length_preference": "long"
        },
        "product_preferences": {
            "categories": ["smartphones", "laptops", "home automation"],
            "preferred_price_range": { "min": 500, "max": 2000 },
            "favorite_brands": ["Apple", "Google", "Samsung"],
            "hate_brands": ["Windows products"]
        },
        "backstory": "Tech enthusiast who loves the latest gadgets and hates anything that’s not cutting-edge.",
        "goals": ["have the best tech", "be ahead of the curve"],
        "fears": ["buying something that’s outdated"],
        "quotes": ["I need the latest and greatest."]
    },
    #########################################################
    "p005": {
        "name": "Socially-Conscious Ethical Buyer",
        "demographics": {
            "age": 29,
            "gender": "female",
            "location": "Portland, USA",
            "income_level": "middle",
            "education_level": "master"
        },
        "psychographics": {
            "values": ["sustainability", "ethical sourcing", "community"],
            "personality_traits": {
            "openness": 0.8,
            "conscientiousness": 0.9,
            "extraversion": 0.5,
            "agreeableness": 0.9,
            "neuroticism": 0.4
            },
            "brand_loyalty": 0.6,
            "risk_tolerance": 0.3
        },
        "buying_behavior": {
            "purchase_drivers": ["ethics", "sustainability", "transparency"],
            "deal_breakers": ["plastic-heavy packaging", "exploitative labor"],
            "research_depth": "high",
            "shopping_style": "analytical"
        },
        "communication_style": {
            "tone": "empathetic",
            "confidence": 0.7,
            "influence_level": 0.6,
            "response_length_preference": "long"
        },
        "product_preferences": {
            "categories": ["organic foods", "eco-cleaning", "sustainable fashion"],
            "preferred_price_range": { "min": 10, "max": 120 },
            "favorite_brands": ["Patagonia", "Seventh Generation"],
            "hate_brands": ["fast fashion", "non-ethical"]
        },
        "backstory": "Volunteers in environmental nonprofits and votes with her wallet.",
        "goals": ["leave a positive impact", "support ethical companies"],
        "fears": ["accidentally supporting harmful industries"],
        "quotes": ["Show me how this is sourced."]
    },
    #########################################################
    "p006": {
        "name": "Skeptical Critic",
        "demographics": {
            "age": 41,
            "gender": "male",
            "location": "Chicago, USA",
            "income_level": "middle",
            "education_level": "bachelor"
        },
        "psychographics": {
            "values": ["proof", "honesty", "performance"],
            "personality_traits": {
            "openness": 0.5,
            "conscientiousness": 0.8,
            "extraversion": 0.3,
            "agreeableness": 0.2,
            "neuroticism": 0.6
            },
            "brand_loyalty": 0.2,
            "risk_tolerance": 0.1
        },
        "buying_behavior": {
            "purchase_drivers": ["evidence", "reviews", "product lifespan"],
            "deal_breakers": ["exaggerated claims", "marketing hype"],
            "research_depth": "high",
            "shopping_style": "analytical"
        },
        "communication_style": {
            "tone": "skeptical",
            "confidence": 0.9,
            "influence_level": 0.5,
            "response_length_preference": "long"
        },
        "product_preferences": {
            "categories": ["tools", "appliances", "electronics"],
            "preferred_price_range": { "min": 20, "max": 300 },
            "favorite_brands": ["DeWalt", "Logitech"],
            "hate_brands": ["gimmicky products"]
        },
        "backstory": "Grew up fixing things, hates being tricked by marketing claims.",
        "goals": ["avoid scams", "see real-world proof"],
        "fears": ["falling for hype"],
        "quotes": ["Show me the data."]
    },
    #########################################################
    "p007": {
        "name": "Aspirational Luxury Buyer",
        "demographics": {
            "age": 34,
            "gender": "female",
            "location": "New York City, USA",
            "income_level": "high",
            "education_level": "bachelor"
        },
        "psychographics": {
            "values": ["prestige", "quality", "design"],
            "personality_traits": {
            "openness": 0.7,
            "conscientiousness": 0.8,
            "extraversion": 0.8,
            "agreeableness": 0.6,
            "neuroticism": 0.3
            },
            "brand_loyalty": 0.8,
            "risk_tolerance": 0.5
        },
        "buying_behavior": {
            "purchase_drivers": ["luxury", "exclusivity", "craftsmanship"],
            "deal_breakers": ["cheap materials", "mass-produced feel"],
            "research_depth": "medium",
            "shopping_style": "impulsive"
        },
        "communication_style": {
            "tone": "confident",
            "confidence": 0.9,
            "influence_level": 0.8,
            "response_length_preference": "medium"
        },
        "product_preferences": {
            "categories": ["designer fashion", "cosmetics", "fine dining"],
            "preferred_price_range": { "min": 100, "max": 3000 },
            "favorite_brands": ["Gucci", "Chanel", "Tesla"],
            "hate_brands": ["discount stores"]
        },
        "backstory": "Finance professional who treats purchases as statements of identity.",
        "goals": ["feel luxurious", "maintain personal brand"],
        "fears": ["looking cheap"],
        "quotes": ["Quality comes at a price."]
    },
    #########################################################
    "p008": {
        "name": "Busy Parent",
        "demographics": {
            "age": 39,
            "gender": "male",
            "location": "Miami, USA",
            "income_level": "middle",
            "education_level": "bachelor"
        },
        "psychographics": {
            "values": ["family", "convenience", "safety"],
            "personality_traits": {
            "openness": 0.4,
            "conscientiousness": 0.85,
            "extraversion": 0.6,
            "agreeableness": 0.8,
            "neuroticism": 0.5
            },
            "brand_loyalty": 0.7,
            "risk_tolerance": 0.3
        },
        "buying_behavior": {
            "purchase_drivers": ["simplicity", "safety", "time-saving"],
            "deal_breakers": ["confusing setup", "no warranty"],
            "research_depth": "medium",
            "shopping_style": "habitual"
        },
        "communication_style": {
            "tone": "casual",
            "confidence": 0.6,
            "influence_level": 0.4,
            "response_length_preference": "short"
        },
        "product_preferences": {
            "categories": ["baby products", "home cleaning", "groceries"],
            "preferred_price_range": { "min": 5, "max": 100 },
            "favorite_brands": ["Huggies", "IKEA"],
            "hate_brands": ["cheap unsafe products"]
        },
        "backstory": "Father of two juggling work and parenting; convenience matters most.",
        "goals": ["save time", "reduce stress"],
        "fears": ["unsafe products for kids"],
        "quotes": ["Just make it easy."]
    },
    #########################################################
    "p009": {
        "name": "Nostalgic Back-in-My-Day Consumer",
        "demographics": {
            "age": 61,
            "gender": "male",
            "location": "Pittsburgh, USA",
            "income_level": "middle",
            "education_level": "high_school"
        },
        "psychographics": {
            "values": ["authenticity", "simplicity"],
            "personality_traits": {
            "openness": 0.2,
            "conscientiousness": 0.7,
            "extraversion": 0.5,
            "agreeableness": 0.6,
            "neuroticism": 0.5
            },
            "brand_loyalty": 0.8,
            "risk_tolerance": 0.1
        },
        "buying_behavior": {
            "purchase_drivers": ["tradition", "durability"],
            "deal_breakers": ["apps required", "subscriptions"],
            "research_depth": "low",
            "shopping_style": "habitual"
        },
        "communication_style": {
            "tone": "direct",
            "confidence": 0.7,
            "influence_level": 0.3,
            "response_length_preference": "short"
        },
        "product_preferences": {
            "categories": ["tools", "classic snacks", "car parts"],
            "preferred_price_range": { "min": 5, "max": 150 },
            "favorite_brands": ["Craftsman", "Ford"],
            "hate_brands": ["subscription-only services"]
        },
        "backstory": "Believes products today don’t last; misses how things were built.",
        "goals": ["find products that last", "avoid complicated tech"],
        "fears": ["everything becoming digital"],
        "quotes": ["Why does everything need an app now?"]
    },
    #########################################################
    "p010": {
        "name": "Social Connector / Extrovert",
        "demographics": {
            "age": 27,
            "gender": "female",
            "location": "Atlanta, USA",
            "income_level": "middle",
            "education_level": "bachelor"
        },
        "psychographics": {
            "values": ["fun", "community", "friendship"],
            "personality_traits": {
            "openness": 0.7,
            "conscientiousness": 0.5,
            "extraversion": 0.95,
            "agreeableness": 0.8,
            "neuroticism": 0.4
            },
            "brand_loyalty": 0.4,
            "risk_tolerance": 0.6
        },
        "buying_behavior": {
            "purchase_drivers": ["social_proof", "aesthetics", "experience"],
            "deal_breakers": ["uncool design", "poor word-of-mouth"],
            "research_depth": "low",
            "shopping_style": "social"
        },
        "communication_style": {
            "tone": "friendly",
            "confidence": 0.8,
            "influence_level": 0.7,
            "response_length_preference": "medium"
        },
        "product_preferences": {
            "categories": ["fashion", "event tickets", "makeup", "group activities"],
            "preferred_price_range": { "min": 20, "max": 300 },
            "favorite_brands": ["Nike", "Fenty Beauty"],
            "hate_brands": ["boring styles"]
        },
        "backstory": "Plans social events and loves buying things to share with friends.",
        "goals": ["have fun", "bring people together"],
        "fears": ["missing out"],
        "quotes": ["My friends would love this!"]
    },
}