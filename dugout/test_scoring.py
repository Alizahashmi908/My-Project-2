from dugout.points import hightest_bonus
from points.py import Run_Bonus 

def test_fifty_earns_sixteen():
    """A player who scores 50 run earns 16 points."""

    assert highest_bonus(50, Run_Bonus)  == 16
