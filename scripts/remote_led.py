#!/usr/bin/env python3
"""
Proyecto: Remote LED desde ROS hacia Arduino Uno
Autor: Jesús López
Fecha: 25/11/2025

Descripción:
Este script en Python actúa como publisher en ROS. Envía mensajes
std_msgs/Bool al tópico /toggle_led, que son recibidos por el Arduino Uno
a través de rosserial. El LED conectado al pin 13 se enciende o apaga
según la tecla presionada por el usuario.

Entorno:
- Ubuntu 20.04
- ROS Noetic
- Arduino Uno con rosserial_arduino
- Submódulo turtle_robot_sketchbook en branch feature/arduino_uno

Flujo ROS:
1. Este nodo publica mensajes Bool en el tópico /toggle_led.
2. rosserial transmite los mensajes hacia el Arduino por USB.
3. El Arduino recibe el mensaje y prende/apaga el LED.
4. El usuario controla manualmente el estado presionando teclas.

Teclas:
    'a' → Encender LED (True)
    'b' → Apagar LED (False)

Ejemplo de ejecución:
    chmod +x scripts/remote_led.py
    rosrun COYOTE_ROBOT remote_led.py
"""

import rospy
from std_msgs.msg import Bool

def remote_led():
    rospy.init_node('remote_led_publisher', anonymous=True)

    # PUBLICADOR correcto /toggle_led
    pub = rospy.Publisher('/toggle_led', Bool, queue_size=10)

    rospy.loginfo("Remote LED listo.")
    rospy.loginfo("Presiona '1' → LED ON")
    rospy.loginfo("Presiona '0' → LED OFF")
    rospy.loginfo("Ctrl+C para salir.\n")

    while not rospy.is_shutdown():
        tecla = input("Ingresa tecla (1/0): ")

        msg = Bool()

        if tecla.lower() == "1":
            msg.data = True
            pub.publish(msg)
            rospy.loginfo("Enviado → True (LED ON)")

        elif tecla.lower() == "0":
            msg.data = False
            pub.publish(msg)
            rospy.loginfo("Enviado → False (LED OFF)")

        else:
            rospy.logwarn("Tecla no válida (usa '1' o '0').")

        rospy.sleep(0.1)

if __name__ == '__main__':
    try:
        remote_led()
    except rospy.ROSInterruptException:
        pass

