# pylint: skip-file
import pytest

from datetime import datetime, timedelta, date
from rentflix_oop import Video, Customer, VideoStore, VendingMachine, DVD, Rental

today = datetime.now()
current_year = today.year
current_month = today.month
current_day = today.day
fortnight = timedelta(days=14)

customer = Customer("Randy", "Orton", "10/10/2000")
consumer = Customer("Rey", "Mysterio", '09/09/1990')


@pytest.fixture
def the_odyssey():
    return Video('The Odyssey', 2026, 1000)

@pytest.fixture
def the_matrix():
    return Video('The Matrix', 1999, 150)

def test_video_display_price(the_matrix):
    assert the_matrix.display_price() == '£5.00'


def test_video_title(the_matrix):
    assert the_matrix.display_title() == 'The Matrix (1999)'


def test_video_release_after_1900():
    with pytest.raises(Exception):
        Video('The Dreyfus Affair', 1899, 13)


def test_video_price_regular():
    video = Video('Mission Impossible 8', datetime.now().year, 90)
    assert video.rental_price() == 1000


def test_video_price_previous_years():
    video = Video('The Mummy', 1999, 124)
    assert video.rental_price() == 500


def test_video_price_extra_long():
    video = Video("Zack Snyder's Justice League",  datetime.now().year, 242)
    assert video.rental_price() == 2000


def test_video_extra_long_previous_year():
    video = Video('Fellowship of the Ring: Extended Edition', 2001, 250)
    assert video.rental_price() == 1000


def test_video_has_title():
    with pytest.raises(Exception):
        Video(None, 2010, 90)


def test_video_display_price(the_odyssey):
    assert the_odyssey.display_price() == '£20.00'


def test_customer_name():
    john = Customer('John', 'Smith', '24/01/1980')
    assert john.get_full_name() == 'John Smith'


def test_video_runtime_is_neg():
    with pytest.raises(Exception):
        Video('The Dreyfus Affair', 1999, -4)


def test_video_title_not_str():
    with pytest.raises(Exception):
        Video(True, 1999, 204)


def test_video_year_not_int():
    with pytest.raises(Exception):
        Video('The Dreyfus Affair', "1999", 100)


def test_video_runtime_not_int():
    with pytest.raises(Exception):
        Video('The Dreyfus Affair', 1999, "-4")


def test_video_release_after_2026():
    with pytest.raises(Exception):
        Video('The Dreyfus Affair', 2999, 244)


def test_getting_customer_age():
    customer = Customer("shawn", "awanayah", "04/12/2003")
    assert customer.get_age() == 22


def test_DOB_year_is_over_current_year():
    with pytest.raises(Exception):
        Customer("John", "cena", '24/01/2027')


def test_DOB_is_month_past_current_():
    with pytest.raises(Exception):
        Customer("John", "cena", '14/11/2026')


def test_DOB_is_days_past_current_date():
    with pytest.raises(Exception):
        Customer("John", "cena", '20/10/2026')


def test_customer_is_over_13():
    john = Customer('John', 'Smith', '24/01/1980')
    assert john.get_age() == 46


def test_customer_is_under_13():
    with pytest.raises(Exception):
        Customer("John", "cena", '24/01/2020')


def test_customer_is_13():
    with pytest.raises(Exception):
        Customer("John", "cena", '24/01/2013')


def test_video_store_has_0_stock():
    with pytest.raises(Exception):
        VideoStore([])


def test_video_store_finds_a_movie():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    assert store.find_video_by_title("UP") == f"Up ({2000})"


def test_all_videos_in_VideoStore_are_initially_available():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    assert all(store.availability[vid.title] == True
               for vid in store.stock) == True


def test_all_videos_in_VideoStore_are_class_Video():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    assert all(isinstance(vid, Video) for vid in store.stock) == True


def test_is_video_in_VideoStore_avaialable():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    assert store.is_available("UP") == True


def test_video_is_not_in_VideoStore():
    with pytest.raises(Exception):
        VideoStore([Video('UP', 2000, 100), Video(
            'Heat', 2005, 200)]).is_available("Lost")


def test_not_rent_video_as_not_in_VideoStore():
    with pytest.raises(Exception):
        VideoStore([Video('UP', 2000, 100), Video(
            'Heat', 2005, 200)]).rent_video("Lost", customer)


def test_can_rent_video():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    assert isinstance(store.rent_video("UP", customer), Rental) == True


def test_video_is_unavailable_if_rented():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    store.rent_video("UP", customer)
    assert store.availability["Up"] == False


def test_not_rent_video_if_unavailable():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    store.rent_video("UP", customer)
    with pytest.raises(Exception):
        store.rent_video("UP", consumer)


def test_rental_video_due_date_is_2_weeks_away():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    rental = store.rent_video("UP", customer)
    assert rental.due_date == date.strptime("30/10/2026", "%d/%m/%Y")


def test_return_date_for_rental_is_wrong_format():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    rental = store.rent_video("UP", customer)
    with pytest.raises(Exception):
        store.return_video(rental, "2026/10/10")


def test_return_date_for_rental_is_DD_MM_YYYY():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    rental = store.rent_video("UP", customer)
    with pytest.raises(Exception):
        store.return_video(rental, "20-10-2026")


def test_video_is_available_when_returned():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    rental = store.rent_video("UP", customer)
    store.return_video(rental, "2026-10-20")
    assert store.availability["Up"] == True


def test_oustanding_fine_for_Customer_is_initally_0():
    assert customer.outstanding_fine == 0


def test_video_is_returned_before_due_date():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    rental = store.rent_video("UP", customer)
    store.return_video(rental, "2026-10-20")
    assert rental.customer.outstanding_fine == 0


def test_video_is_returned_after_due_date_film_year_2026():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    video3 = Video('BND', 2026, 300)
    store = VideoStore([video1, video2, video3])
    rental = store.rent_video("BND", customer)
    store.return_video(rental, "2026-12-30")
    assert rental.customer.outstanding_fine == 1500


def test_video_is_returned_after_due_date_film_year_not_2026():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    rental = store.rent_video("UP", consumer)
    store.return_video(rental, "2026-12-30")
    assert rental.customer.outstanding_fine == 1000


def test_video_is_initally_rewound():
    video1 = Video('UP', 2000, 100)
    assert video1.is_rewound == True


def test_video_is_not_rewound_after_watch():
    video1 = Video('UP', 2000, 100)
    video1.watch()
    assert video1.is_rewound == False


def test_rewind_a_watched_video():
    video1 = Video('UP', 2000, 100)
    video1.watch()
    video1.rewind()
    assert video1.is_rewound == True


def test_can_not_watch_a_video_not_rewound():
    video1 = Video('UP', 2000, 100)
    video1.watch()
    with pytest.raises(Exception):
        video1.watch()


def test_returned_video_not_rewound():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2005, 200)
    store = VideoStore([video1, video2])
    rental = store.rent_video("UP", consumer)
    rental.video.watch()
    with pytest.raises(Exception):
        store.return_video(rental, "2026-12-20")


def test_customer_with_fine_of_5000_or_more_can_not_rent():
    video1 = Video('UP', 2000, 100)
    video2 = Video('Heat', 2026, 200)
    video3 = Video('BND', 2026, 300)
    video4 = Video('Obsession', 2026, 400)
    video5 = Video('Emoji Movie', 2020, 400)
    store = VideoStore([video1, video2, video3, video4, video5])
    rental1 = store.rent_video("BND", customer)
    rental2 = store.rent_video("Obsession", customer)
    rental3 = store.rent_video("Heat", customer)
    rental4 = store.rent_video("UP", customer)
    store.return_video(rental1, "2026-12-30")
    store.return_video(rental2, "2026-11-30")
    store.return_video(rental3, "2026-11-15")
    store.return_video(rental4, "2026-11-15")
    with pytest.raises(Exception):
        store.rent_video("Emoji Movie", customer)


def test_DVD_inherits_from_Video():
    vhs = Video('The Matrix', 1999, 150)
    dvd = DVD('The Matrix', 1999, 150)

    assert (vhs.display_title() == dvd.display_title()) == True


def test_DVD_price_is_100_more_than_video():
    vhs = Video('The Matrix', 1999, 150)
    dvd = DVD('The Matrix', 1999, 150)

    assert (vhs.rental_price() + 100 == dvd.rental_price()) == True


def test_VendingMachine_can_not_hold_more_than_5_DVDs():
    dvd1 = DVD('UP', 2000, 100)
    dvd2 = DVD('Heat', 2026, 200)
    dvd3 = DVD('BND', 2026, 300)
    dvd4 = DVD('Obsession', 2026, 400)
    dvd5 = DVD('Emoji Movie', 2020, 400)
    dvd6 = DVD('The Matrix', 1999, 150)
    with pytest.raises(Exception):
        VendingMachine([dvd1, dvd2, dvd3, dvd4, dvd5, dvd6])


def test_VendingMachine_does_not_give_out_fines():
    dvd1 = DVD('UP', 2000, 100)
    dvd2 = DVD('Heat', 2026, 200)
    dvd3 = DVD('BND', 2026, 300)
    dvd4 = DVD('Obsession', 2026, 400)
    dvd5 = DVD('Emoji Movie', 2020, 400)
    original_debt = consumer.outstanding_fine
    ven_machine = VendingMachine([dvd1, dvd2, dvd3, dvd4, dvd5])
    rented_dvd = ven_machine.rent_video("Emoji Movie", consumer)
    ven_machine.return_video(rented_dvd, '2029-12-30')
    assert (original_debt == rented_dvd.customer.outstanding_fine) == True


def test_dvd_does_not_need_to_be_rewound_to_return_it():
    dvd1 = DVD('UP', 2000, 100)
    dvd2 = DVD('Heat', 2026, 200)
    dvd3 = DVD('BND', 2026, 300)
    dvd4 = DVD('Obsession', 2026, 400)
    dvd5 = DVD('Emoji Movie', 2020, 400)
    ven_machine = VendingMachine([dvd1, dvd2, dvd3, dvd4, dvd5])
    rented_dvd = ven_machine.rent_video("Emoji Movie", consumer)
    rented_dvd.video.watch()
    ven_machine.return_video(rented_dvd, '2026-10-20')

    assert ven_machine.availability["Emoji Movie"] == True
