"""NEXVORA course catalogue: 16 courses x 5 lessons x 3 quiz questions."""
from .content_1 import COURSES as _PART_1
from .content_2 import COURSES as _PART_2
from .content_3 import COURSES as _PART_3
from .content_4 import COURSES as _PART_4

COURSES = _PART_1 + _PART_2 + _PART_3 + _PART_4
