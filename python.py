class Movie:
    """A class representing a movie with attributes for title, year, director, and duration."""
    def __init__(self, title, year, director, duration):
        if not title or title.strip() == "":
            raise ValueError("Title cannot be empty")  
        if year < 1895:
            raise ValueError("Year must be 1895 or later")       
        if not director or director.strip() == "":
            raise ValueError("Director cannot be empty") 
        if duration <= 0:
            raise ValueError("Duration must be a positive number")                                                                                                         
        self.title = title
        self.year = year
        self.director = director
        self.duration = duration
    
    def __str__(self):
        return f"{self.title} ({self.year}) - {self.duration} min, {self.director}"

class TVSeries(Movie):
    """A class representing a TV series, inheriting from Movie, with additional attributes for seasons and total episodes."""
    def __init__(self, title, year, director, duration, seasons, total_episodes):
        super().__init__(title, year, director, duration)
        if seasons < 1:
            raise ValueError("Seasons must be 1 or more")
        if total_episodes < 1:
            raise ValueError("Total episodes must be 1 or more")
        self.seasons = seasons
        self.total_episodes = total_episodes

    def __str__(self):
        return f"{self.title} ({self.year}) - {self.seasons} seasons, {self.total_episodes} episodes, {self.duration} min, {self.director}"

class MediaCatalogue:
    def __init__(self):
        self.items = []

    def add(self, media_item):
        self.items.append(media_item)

    def __str__(self):
       if not self.items:
           return "Media catalogue is empty"
       
       result = f"Media catalogue contains {len(self.items)} items:\n\n"

       for item in enumerate(self.items,1):
           result += f"{item[0]:>2}. {item[1]}\n"  
       return result

#Lancement of the Movie class
catalogue = MediaCatalogue()
try:
    m1 = Movie("Inception", 2010, "Christopher Nolan", 148)
    catalogue.add(m1)
    m2 = Movie("The Matrix", 1999, "The Wachowskis", 136)
    catalogue.add(m2)
    series1 = TVSeries("Breaking Bad", 2008, "Vince Gilligan", 47, 5, 62)
    catalogue.add(series1)
    series2 = TVSeries("Game of Thrones", 2011, "David Benioff & D. B. Weiss", 57, 8, 73)
    catalogue.add(series2)
    print(catalogue)
except ValueError as e:
    print(f"Error: {e}")