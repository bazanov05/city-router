from enum import Enum


class TimeOfDay(Enum):
    """
    Represents the time of day for routing calculations.
    Used as a standardized label to select the correct edge weight
    (travel time) from the graph, including special night-time logic.
    """
    RANO =       'rano'
    POPOLUDNIE = 'popoludnie'
    WIECZOR =    'wieczor'
    NOC =        'noc'
