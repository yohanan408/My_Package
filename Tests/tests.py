from My_Package import myModule
def test_top_n():
    
    """make sure top_n runs correctly
    """
    assert myModule.top_n([7, 3, 5, 9, 2], 3) == [9, 7, 5], "incorrect"
    assert myModule.top_n([5, 3, 98, 4], 2) == [98, 5], "incorrect"
    assert myModule.top_n([6, 8, 34, 7, 76], 4) == [76, 34, 8, 7], "incorrect"