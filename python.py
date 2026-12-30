class Movie:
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
    m = Movie("Inception", 2010, "Christopher Nolan", 148)
    catalogue.add(m)
    print(catalogue)
except ValueError as e:
    print(f"Error: {e}")