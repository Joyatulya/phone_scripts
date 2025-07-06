import network
import geo
def is_at_home():
    at_home = False
    at_home = network.is_at_home_wifi()
    if at_home:
        return True
