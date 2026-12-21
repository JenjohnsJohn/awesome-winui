def layout(width, selected, destinations):
    mode = "expanded" if width >= 1008 else "compact"
    page = selected if selected in destinations else next(iter(destinations), None)
    return mode, page


if __name__ == "__main__":
    assert layout(800,"x",["a","x"]) == ("compact","x")
    assert layout(1008,"x",["a","x"]) == ("expanded","x")
    assert layout(500,"x",[]) == ("compact",None)
    print("All examples passed")
