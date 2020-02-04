#!/usr/bin/env python
# license removed for brevity
import rospy
from std_msgs.msg import Int32

class batteryPublisher(object):

    def __init__(self, depleation_time = 15.0):
        self._battery_pub = rospy.Publisher('/rbkairos/battery_level', Int32, queue_size=10)
        self._battery_value = Int32()
        self._max_percentage = 100
        self._rate = rospy.Rate(2)
        self.init_time = rospy.get_time()
        self.now_time = rospy.get_time()
        # Time that all the battery wil be spent
        self._depleation_time = depleation_time

    def start_battery_depletion(self):

        for i in range(self._max_percentage+1):
            self._battery_value.data = self._max_percentage - i
            rospy.loginfo("Battery="+str(self._battery_value.data)+"%")
            self._battery_pub.publish(self._battery_value)
            self._rate.sleep()

    def check_battery_level(self):
        self.now_time = rospy.get_time()
        delta = self.now_time - self.init_time
        depletion_battery_percentage = int(delta / self._depleation_time) + 100)
        if depletion_battery_percentage > 100:
            battery_percentage = 0
        else:
            battery_percentage = 1.0 / depletion_battery_percentage





if __name__ == '__main__':
    rospy.init_node('talker', anonymous=True)
    batepub_object = batteryPublisher(depleation_time = 30.0)
    try:
        batepub_object.start_battery_depletion()
    except rospy.ROSInterruptException:
        pass