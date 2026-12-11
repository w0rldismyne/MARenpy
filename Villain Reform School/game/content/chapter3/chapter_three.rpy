label chapter_three:

    # Intro
    $ current_chapter = c_chapter_three

    # Funny visual bug if this is not here during the next flashback
    #call investigation_check

    $ set_profile_availability("chisei", c_i_profile_available)
    $ set_profile_availability("dyre", c_i_profile_available)
    $ set_profile_availability("ichita", c_i_profile_available)
    $ set_profile_availability("kazz", c_i_profile_available)
    $ set_profile_availability("kietsu", c_i_profile_available)
    $ set_profile_availability("kitsune", c_i_profile_available)
    $ set_profile_availability("mariko", c_i_profile_hidden)
    $ set_profile_availability("momoko", c_i_profile_available)
    $ set_profile_availability("nanase", c_i_profile_available)
    $ set_profile_availability("mu", c_i_profile_available)
    $ set_profile_availability("rei", c_i_profile_available)
    $ set_profile_availability("rise", c_i_profile_hidden)
    $ set_profile_availability("setsuna", c_i_profile_available)
    $ set_profile_availability("shoma", c_i_profile_available)
    $ set_profile_availability("taiga", c_i_profile_available)
    $ set_profile_availability("yoku", c_i_profile_available)

    call chapter3_day1_event1
    call chapter3_day1_event2
    call chapter3_day1_event3
    call chapter3_day1_event4
    call chapter3_day1_night

    call chapter3_day2_event1

    call chapter3_classes

    call chapter3_day2_event2
    call chapter3_day2_event3
    call chapter3_day2_event4
    call chapter3_day2_night

    call chapter3_day3_event1
    call chapter3_day3_event2
    call chapter3_day3_event3
    call chapter3_day3_event4
    call chapter3_day3_night

    call chapter3_day4_event1
    call chapter3_day4_event2
    call chapter3_day4_event3
    call chapter3_day4_event4
    call chapter3_day4_night

    call chapter3_day5_event1
    call chapter3_day5_event2
    call chapter3_day5_event3
    call chapter3_day5_event4

    return