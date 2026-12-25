from shorts_hook_lab.analyzer import analyze
def test_good():
    r=analyze(["You paid $90. Why did balance drop $30?","But here is the real trap.","Interest eats it.","Comment your balance.","Subscribe for next."])
    assert r["score"]>=50
def test_empty():
    assert analyze([])["score"]==0
