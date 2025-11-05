
events = [
    {"title": "Math", "start": "09:00", "end": "10:30"},
    {"title": "English", "start": "10:00", "end": "11:00"}
]


def is_overlapping(event1, event2):
    start_time_1 = int(event1['start'][:2]) * 60 + int(event1['start'][3:])
    end_time_1 = int(event1['end'][:2]) * 60 + int(event1['end'][3:])

    start_time_2 = int(event2['start'][:2]) * 60 + int(event2['start'][3:])
    end_time_2 = int(event2['end'][:2]) * 60 + int(event2['end'][3:])

    if end_time_1 <= start_time_2 or end_time_2 <= start_time_1:
        return False
    else:
        return True


for i in range(len(events)):
    for j in range(i + 1, len(events)):
        if is_overlapping(events[i], events[j]):
            print(f'Конфликт: {events[i]["title"]} ({events[i]["start"]}-{events[i]["end"]}) '
                  f'и {events[j]["title"]} ({events[j]["start"]}-{events[j]["end"]})')
