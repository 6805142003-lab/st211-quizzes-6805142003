from weather import describe_wether

def test_weather_description():
    result = describe_wether()
    assert result in ["Freezing", "Cold", "Pleasant" , "Hot"]