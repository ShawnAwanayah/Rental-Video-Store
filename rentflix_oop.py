from datetime import datetime, timedelta, date

today = datetime.now()
current_year = today.year
current_month = today.month
current_day = today.day
fortnight = timedelta(days=14)


class Video:
    """ A VHS tape of a movie"""

    def __init__(self, title: str, year: int, runtime: int):
        """Constructor function for a video class
        initialising the title, year and runtime of a video"""
        self.title = title.title()
        self.year = year
        self.runtime = runtime
        self.is_rewound = True
        if self.year < 1900:
            raise ValueError("This movie is before 1990")
        elif not isinstance(self.title, str):
            raise TypeError("This is not a valid movie title")
        elif runtime < 0:
            raise ValueError("A movie can not have a negative runtime")
        elif not isinstance(self.year, int):
            raise TypeError("This is not in integer format"
                            "which is required for a year")
        elif not isinstance(self.runtime, int):
            raise TypeError("This is not an integer format"
                            "which is required for movie duration in minutes")
        elif self.year > current_year:
            raise ValueError("Movie has not come out yet")
        elif len(self.title) == 0:
            raise ValueError("0 characters have been entered")

    def display_title(self):
        """ Displays the movie and the year it premiered"""
        return f"{self.title} ({self.year})"

    def rental_price(self):
        """ Calculates the price of a Video from the runtime and the year it premiered"""
        price = 500
        if self.year == current_year:
            price *= 2
        if self.runtime >= 240:
            price *= 2
        return price

    def display_price(self):
        """ Displays the price of a Video"""
        return f"£{self.rental_price() / 100:.2f}"

    def watch(self):
        """ Watches a Video until the end,
        if Video is at the end then it raises an Exception"""
        if self.is_rewound:
            self.is_rewound = False
        else:
            raise ValueError("Video will not play from the start")

    def rewind(self):
        """ Rewinds a Video until the beginning,
        if Video is at the start then it raises an Exception"""
        if self.is_rewound:
            raise ValueError(
                "Can not rewind a video that plays from the beginning")
        else:
            self.is_rewound = True


class Customer:
    ''' Person trying to rent a DVD or Video'''

    def __init__(self, first_name: str, last_name: str, d_o_b: str):
        """ Constructor function for a Customer class, initliasing their name
        and date of birth"""
        self.first_name = first_name.title()
        self.last_name = last_name.title()
        self.d_o_b = datetime.strptime(d_o_b, "%d/%m/%Y")
        self.outstanding_fine = 0
        if self.get_age() < 14:
            raise ValueError("Only people over 13 can rent a video")

    def get_full_name(self):
        ''' Formats a customer's full name'''
        return f"{self.first_name} {self.last_name}"

    def get_age(self):
        ''' Caluclates a person's age from their date of birth'''
        age = today.year - self.d_o_b.year
        if self.d_o_b.year > today.year:
            raise ValueError("Not a viable date of birth")
        elif self.d_o_b.year == today.year and self.d_o_b.month > today.month:
            raise ValueError("Not a viable date of birth")
        elif self.d_o_b.year == today.year and self.d_o_b.month == today.month and self.d_o_b.day > today.day:
            raise ValueError("Not a viable date of birth")
        if self.d_o_b.month > today.month:
            age -= 1
        elif self.d_o_b.month >= today.month and self.d_o_b.day > today.day:
            age -= 1
        return age

    def pay_off_fine(self):
        ''' Shows a customer their fine
          and allows customer to pay off a certain amount of their fine'''
        if self.outstanding_fine == 0:
            raise ValueError("There is no need to pay anything")

        amount = input(
            f"Your current debt is £{self.outstanding_fine/100:.2f}, how much would you like to pay off (in pence)? ")
        try:
            amount_paid = int(amount)
        except:
            raise ValueError("You must only enter digits")
        if amount_paid < 0:
            raise ValueError("Money can not be negative")
        if amount_paid > self.outstanding_fine:
            self.outstanding_fine = 0
        else:
            self.outstanding_fine -= amount_paid
        return f"Oustanding debt: £{self.outstanding_fine/100:.2f}"


class Rental:
    """ Helper class for a rented Video or DVD """

    def __init__(self, video: Video, customer: Customer, due_date: datetime):
        """ Constructor function for a Rental class, initliasing the Video/DVD,
        customer who rented the movie and the day in which it must be returned"""

        self.video = video
        self.customer = customer
        self.due_date = due_date


class VideoStore:
    ''' Store which holds a collection of video tapes'''

    def __init__(self, stock: list[Video]):
        """ Constructor function for a VideoStore class, initliasing the number of Video tapes
        and their availability"""
        if not (1 <= len(stock) <= 10):
            raise ValueError("Not the correct quantity for stock")
        self.stock = stock
        self.availability = {}
        for video in self.stock:
            self.availability[video.title] = True

    def search_for_video(self, title: str):
        """ Searches for a video based on the title regardless of case"""
        for video in self.stock:
            if video.title.lower() == title.lower():
                return video
        raise ValueError(f"{title.title()} is not found in the system")

    def find_video_by_title(self, title):
        """Finds and prints a searched for movie's title and year it premiered"""
        return self.search_for_video(title.title()).display_title()

    def is_available(self, title):
        """Checks to see if a video is in stock and if it is rented or not"""
        vid_name = title.title()
        if vid_name in self.availability:
            return self.availability[vid_name]
        raise ValueError("We do not own this video")

    def rent_video(self, title: str, customer: Customer):
        """Allows a customer to rent a video if its in the store and will return a
        Rental class consisting of the video, the customer and a deadline of 2
        weeks to give it back"""
        vid_name = title.title()
        if customer.outstanding_fine > 5000:
            raise ValueError("Outstanding fines are too high!!")
        if self.is_available(vid_name):
            self.availability[vid_name] = False
            due_date = today + fortnight
            due_date = due_date.strftime("%d/%m/%Y, %H:%M:%S").split()
            due_date = due_date[0][:-1]
            due_date = date.strptime(due_date, "%d/%m/%Y")
            return Rental(self.search_for_video(vid_name), customer, due_date)
        elif not self.is_available(vid_name):
            raise ValueError("This movie is currently rented out")

    def return_video(self, rental: Rental, return_date: str):
        '''Allows customers to return a rented video and if it is after the 2 weeks deadline,
        then they will inccur a fine depending on the year the film premiered'''
        if not rental.video.is_rewound:
            raise ValueError("Must rewind video before returning")
        if not isinstance(rental, Rental):
            raise TypeError("This is not a rental")
        if len(return_date.split("-")) != 3:
            raise ValueError("Not in the YYYY-MM-DD format")
        self.availability[rental.video.title] = True
        try:
            return_date = datetime.strptime(return_date, "%Y-%m-%d")
        except:
            raise ValueError("Not in the YYYY-MM-DD format")
        if self.is_overdue(return_date, rental.due_date):
            self.add_fine(rental, 1000)
            if rental.video.year == 2026:
                self.add_fine(rental, 500)

    def add_fine(self, rental: Rental, fine: int):
        """Adds a fine to a customer"""
        rental.customer.outstanding_fine += fine

    def is_overdue(self, date1: datetime, date2: datetime):
        """Compares 1 date to another to see which one is later,
        implemented to check if a video is return after the deadline"""
        if date1.year > date2.year:
            return True
        elif date1.month > date2.month:
            return True
        elif date1.month >= date2.month and date1.day > date2.day:
            return True
        else:
            return False


class DVD(Video):
    """A DVD of a movie"""

    def __init__(self, title, year, runtime):
        """Construtor function which initialising the same attributes as its superclass Video"""
        super().__init__(title, year, runtime)

    def rental_price(self):
        """Determines the rental prce of a DVD to be £1 more than it would cost as a VHS tape"""
        return super().rental_price() + 100

    def watch(self):
        '''Watches DVD, does not return anything as a DVD does not need to be rewound.
        Method is here to overwrite Video.watch()'''
        pass

    def rewind(self):
        '''Rewinds DVD, does not return anything as a DVD.watch() does nothing.
        Method is here to overwrite Video.rewind()'''
        pass


class VendingMachine(VideoStore):
    """Machine which holds a collection of DVDs"""

    def __init__(self, stock: list[DVD]):
        ''' Constructor function for a VendingMachine class, initliasing the number of DVDs
        and their availability from the super class VideoStore'''
        super().__init__(stock)
        if not (1 <= len(self.stock) <= 5):
            raise ValueError("Not the correct quantity for stock")

    def return_video(self, rental: Rental, return_date: str):
        """Returns a DVD. 
        Method is here to get rid of the late fine penalties in VideoStore.return_video()"""
        if not isinstance(rental, Rental):
            raise TypeError("This is not a rental")
        if len(return_date.split("-")) != 3:
            raise ValueError("Not in the YYYY-MM-DD format")
        self.availability[rental.video.title] = True
