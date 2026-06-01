import random
game_run = True
score =0
instagram_data = [{'name': 'Instagram', 'follower_count': 686, 'description': 'Social media platform', 'country': 'United States'},
                  {'name': 'Cristiano Ronaldo', 'follower_count': 665, 'description': 'Footballer', 'country': 'Portugal'},
                  {'name': 'Lionel Messi', 'follower_count': 506, 'description': 'Footballer', 'country': 'Argentina'},
                  {'name': 'Selena Gomez', 'follower_count': 406, 'description': 'Singer and actress', 'country': 'United States'},
                  {'name': 'Dwayne Johnson', 'follower_count': 383, 'description': 'Actor and wrestler', 'country': 'United States'},
                  {'name': 'Kylie Jenner', 'follower_count': 383, 'description': 'Media personality', 'country': 'United States'},
                  {'name': 'Ariana Grande', 'follower_count': 363, 'description': 'Singer', 'country': 'United States'},
                  {'name': 'Kim Kardashian', 'follower_count': 345, 'description': 'Media personality', 'country': 'United States'},
                  {'name': 'Beyoncé', 'follower_count': 308, 'description': 'Singer', 'country': 'United States'},
                  {'name': 'Khloé Kardashian', 'follower_count': 299, 'description': 'Media personality', 'country': 'United States'},
                  {'name': 'Nike', 'follower_count': 298, 'description': 'Brand', 'country': 'United States'},
                  {'name': 'Justin Bieber', 'follower_count': 292, 'description': 'Singer', 'country': 'Canada'},
                  {'name': 'Kendall Jenner', 'follower_count': 284, 'description': 'Model', 'country': 'United States'},
                  {'name': 'Taylor Swift', 'follower_count': 280, 'description': 'Singer-songwriter', 'country': 'United States'},
                  {'name': 'Virat Kohli', 'follower_count': 276, 'description': 'Cricketer', 'country': 'India'},
                  {'name': 'National Geographic', 'follower_count': 275, 'description': 'Media outlet', 'country': 'United States'},
                  {'name': 'Jennifer Lopez', 'follower_count': 246, 'description': 'Singer and actress', 'country': 'United States'},
                  {'name': 'Neymar Jr', 'follower_count': 230, 'description': 'Footballer', 'country': 'Brazil'},
                  {'name': 'Nicki Minaj', 'follower_count': 226, 'description': 'Rapper', 'country': 'Trinidad and Tobago'},
                  {'name': 'Kourtney Kardashian', 'follower_count': 220, 'description': 'Media personality', 'country': 'United States'},
                  {'name': 'Miley Cyrus', 'follower_count': 213, 'description': 'Singer', 'country': 'United States'},
                  {'name': 'Katy Perry', 'follower_count': 204, 'description': 'Singer', 'country': 'United States'},
                  {'name': 'Zendaya', 'follower_count': 178, 'description': 'Actress', 'country': 'United States'},
                  {'name': 'Kevin Hart', 'follower_count': 177, 'description': 'Comedian and actor', 'country': 'United States'},
                  {'name': 'Cardi B', 'follower_count': 163, 'description': 'Rapper', 'country': 'United States'},
                  {'name': 'Demi Lovato', 'follower_count': 153, 'description': 'Singer', 'country': 'United States'},
                  {'name': 'Rihanna', 'follower_count': 148, 'description': 'Singer and entrepreneur', 'country': 'Barbados'},
                  {'name': 'LeBron James', 'follower_count': 160, 'description': 'Basketball player', 'country': 'United States'},
                  {'name': 'Chris Brown', 'follower_count': 145, 'description': 'Singer', 'country': 'United States'},
                  {'name': 'Drake', 'follower_count': 142, 'description': 'Rapper', 'country': 'Canada'},
                  {'name': 'Ellen DeGeneres', 'follower_count': 136, 'description': 'TV host', 'country': 'United States'},
                  {'name': 'Shakira', 'follower_count': 92, 'description': 'Singer', 'country': 'Colombia'},
                  {'name': 'Billie Eilish', 'follower_count': 124, 'description': 'Singer', 'country': 'United States'},
                  {'name': 'Vin Diesel', 'follower_count': 103, 'description': 'Actor', 'country': 'United States'},
                  {'name': 'Gal Gadot', 'follower_count': 109, 'description': 'Actress', 'country': 'Israel'},
                  {'name': 'Lisa (BLACKPINK)', 'follower_count': 106, 'description': 'Singer', 'country': 'Thailand'},
                  {'name': 'Narendra Modi', 'follower_count': 100, 'description': 'Politician', 'country': 'India'},
                  {'name': 'Shraddha Kapoor', 'follower_count': 96, 'description': 'Actress', 'country': 'India'},
                  {'name': 'Snoop Dogg', 'follower_count': 89, 'description': 'Rapper', 'country': 'United States'},
                  {'name': 'David Beckham', 'follower_count': 89, 'description': 'Footballer', 'country': 'United Kingdom'},
                  {'name': 'Priyanka Chopra', 'follower_count': 92, 'description': 'Actress', 'country': 'India'},
                  {'name': 'Jacqueline Fernandez', 'follower_count': 71, 'description': 'Actress', 'country': 'Sri Lanka'},
                  {'name': 'Alia Bhatt', 'follower_count': 87, 'description': 'Actress', 'country': 'India'},
                  {'name': 'Deepika Padukone', 'follower_count': 81, 'description': 'Actress', 'country': 'India'},
                  {'name': 'Kylian Mbappé', 'follower_count': 124, 'description': 'Footballer', 'country': 'France'},
                  {'name': 'Karol G', 'follower_count': 70, 'description': 'Singer', 'country': 'Colombia'},
                  {'name': 'Bad Bunny', 'follower_count': 48, 'description': 'Singer', 'country': 'Puerto Rico'},
                  {'name': 'Anitta', 'follower_count': 65, 'description': 'Singer', 'country': 'Brazil'},
                  {'name': 'Real Madrid', 'follower_count': 180, 'description': 'Football club', 'country': 'Spain'},
                  {'name': 'FC Barcelona', 'follower_count': 140, 'description': 'Football club', 'country': 'Spain'},
                  {'name': 'Sachin Tendulkar', 'follower_count': 51, 'description': 'Cricketer', 'country': 'India'},
                  {'name': 'Akshay Kumar', 'follower_count': 68, 'description': 'Actor', 'country': 'India'},
                  {'name': 'Emma Watson', 'follower_count': 73, 'description': 'Actress', 'country': 'United Kingdom'},
                  {'name': 'Chris Hemsworth', 'follower_count': 59, 'description': 'Actor', 'country': 'Australia'},
                  {'name': 'Zac Efron', 'follower_count': 62, 'description': 'Actor', 'country': 'United States'},
                  {'name': 'Dua Lipa', 'follower_count': 87, 'description': 'Singer', 'country': 'United Kingdom'},
                  {'name': 'Camila Cabello', 'follower_count': 64, 'description': 'Singer', 'country': 'United States'},
                  {'name': 'Shawn Mendes', 'follower_count': 72, 'description': 'Singer', 'country': 'Canada'},
                  {'name': 'Gigi Hadid', 'follower_count': 77, 'description': 'Model', 'country': 'United States'},
                  {'name': 'Bella Hadid', 'follower_count': 61, 'description': 'Model', 'country': 'United States'},
                  {'name': 'Jennie (BLACKPINK)', 'follower_count': 91, 'description': 'Singer', 'country': 'South Korea'},
                  {'name': 'Jisoo (BLACKPINK)', 'follower_count': 80, 'description': 'Singer', 'country': 'South Korea'},
                  {'name': 'Rosé (BLACKPINK)', 'follower_count': 84, 'description': 'Singer', 'country': 'New Zealand'},
                  {'name': 'Tom Holland', 'follower_count': 66, 'description': 'Actor', 'country': 'United Kingdom'},
                  {'name': 'Millie Bobby Brown', 'follower_count': 64, 'description': 'Actress', 'country': 'United Kingdom'},
                  {'name': 'Will Smith', 'follower_count': 69, 'description': 'Actor', 'country': 'United States'},
                  {'name': 'Jason Statham', 'follower_count': 45, 'description': 'Actor', 'country': 'United Kingdom'},
                  {'name': 'Salman Khan', 'follower_count': 70, 'description': 'Actor', 'country': 'India'},
                  {'name': 'Katrina Kaif', 'follower_count': 81, 'description': 'Actress', 'country': 'India'},
                  {'name': 'Ranveer Singh', 'follower_count': 48, 'description': 'Actor', 'country': 'India'},
                  {'name': 'Shah Rukh Khan', 'follower_count': 49, 'description': 'Actor', 'country': 'India'},
                  {'name': 'Allu Arjun', 'follower_count': 29, 'description': 'Actor', 'country': 'India'},
                  {'name': 'Mahesh Babu', 'follower_count': 14, 'description': 'Actor', 'country': 'India'},
                  {'name': 'Ram Charan', 'follower_count': 16, 'description': 'Actor', 'country': 'India'},
                  {'name': 'Jr NTR', 'follower_count': 10, 'description': 'Actor', 'country': 'India'},
                  {'name': 'BTS', 'follower_count': 78, 'description': 'Music group', 'country': 'South Korea'},
                  {'name': 'V (BTS)', 'follower_count': 69, 'description': 'Singer', 'country': 'South Korea'},
                  {'name': 'Jimin', 'follower_count': 55, 'description': 'Singer', 'country': 'South Korea'},
                  {'name': 'Jungkook', 'follower_count': 58, 'description': 'Singer', 'country': 'South Korea'},
                  {'name': 'Suga', 'follower_count': 51, 'description': 'Singer', 'country': 'South Korea'},
                  {'name': 'RM', 'follower_count': 48, 'description': 'Singer', 'country': 'South Korea'},
                  {'name': 'Jin', 'follower_count': 50, 'description': 'Singer', 'country': 'South Korea'},
                  {'name': 'J-Hope', 'follower_count': 52, 'description': 'Singer', 'country': 'South Korea'},
                  {'name': 'Coldplay', 'follower_count': 29, 'description': 'Band', 'country': 'United Kingdom'},
                  {'name': 'Bruno Mars', 'follower_count': 40, 'description': 'Singer', 'country': 'United States'},
                  {'name': 'Ed Sheeran', 'follower_count': 49, 'description': 'Singer', 'country': 'United Kingdom'},
                  {'name': 'Marshmello', 'follower_count': 42, 'description': 'DJ', 'country': 'United States'},
                  {'name': 'The Weeknd', 'follower_count': 82, 'description': 'Singer', 'country': 'Canada'},
                  {'name': 'Huda Kattan', 'follower_count': 57, 'description': 'Beauty influencer', 'country': 'United States'},
                  {'name': 'MrBeast', 'follower_count': 70, 'description': 'YouTuber', 'country': 'United States'},
                  {'name': 'Khaby Lame', 'follower_count': 81, 'description': 'Content creator', 'country': 'Italy'},
                  {'name': "Charli D'Amelio", 'follower_count': 43, 'description': 'Dancer', 'country': 'United States'},
                  {'name': 'Addison Rae', 'follower_count': 35, 'description': 'Influencer', 'country': 'United States'},
                  {'name': 'Nusr-Et', 'follower_count': 54, 'description': 'Chef', 'country': 'Turkey'},
                  {'name': 'WWE', 'follower_count': 40, 'description': 'Wrestling company', 'country': 'United States'},
                  {'name': 'UEFA Champions League', 'follower_count': 120, 'description': 'Football competition', 'country': 'Europe'},
                  {'name': 'UEFA Euro', 'follower_count': 35, 'description': 'Football tournament', 'country': 'Europe'},
                  {'name': 'NASA', 'follower_count': 98, 'description': 'Space agency', 'country': 'United States'},
                  {'name': 'ESPN', 'follower_count': 29, 'description': 'Sports media', 'country': 'United States'},
                  {'name': 'PUBG Mobile', 'follower_count': 38, 'description': 'Gaming brand', 'country': 'China'}
]


def pick_names():
    pick = random.choice(instagram_data)
    full_name = pick["name"]
    instagram_followers = pick["follower_count"]
    mastery = pick["description"],
    country = pick["country"]
    return full_name,instagram_followers,mastery,country

def winner():

    if name_a == name_b:
        pass
    elif follow_a > follow_b:
        return "a"
    elif follow_a < follow_b:
        return "b"


while game_run:
    name_a,follow_a, description_a, country_a = pick_names()
    name_b,follow_b, description_b,country_b = pick_names()
    print(f"////////////////////////////////{description_a}")
    if name_a == name_b :
        continue
    else:
        print(f" A: {name_a} {description_a} from {country_a} ")

        print(f" B: {name_b} {description_b} from {country_b}")
        answer_user =input("Who have more followers? type 'A' or 'B' :").lower()
        correct_answer = winner()

        if answer_user == correct_answer:
           score += 1
           print(" \10")
           print(f"You're current ,Current Score:{score}")
        elif answer_user != correct_answer:
           game_run = False
           print(" \10")
           print(f"Sorry, that's wrong. Final Score :{score}")


