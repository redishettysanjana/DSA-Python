class Solution(object):
    def toggleLightBulbs(self, bulbs):
        on = set()

        for bulb in bulbs:

            if bulb is on:
                on.remove(bulb)
            else:
                on.add(bulb)
            
      