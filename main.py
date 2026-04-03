# -*- coding: utf-8 -*-
"""
Created on Fri Apr  3 13:23:44 2026

@author: arnau
"""

import os
os.getcwd()
os.chdir(r"C:\Users\arnau\Desktop\Master M1\clean_code\Clean_code_partiel")

from notifications_center import NotificationCenter
from notifications import SMS_Notification, Email_Notification, Internal_Notification

center = NotificationCenter()

client_email = Email_Notification("clientemail@gmail.com")
client_sms = SMS_Notification("0123456789")
support_email = Email_Notification("support@gmail.com")
internal_notif = Internal_Notification("Logistique")

center.add_channel(client_email,"COMMANDE")
center.add_channel(client_sms, "EXPEDITION")
center.add_channel(support_email,"PAIEMENT_REFUSE")
center.add_channel(internal_notif, "ALERTE")

montant = 500
if montant > 400: 
    center.trigger("ALERTE", f"Montant de la commande dépasse 400€, montant actuel de la commande : {montant}€")

center.trigger("COMMANDE","Nouvelle commande reçue.")
center.trigger("EXPEDITION", "Votre colis a été expédié.")
center.trigger("PAIEMENT_REFUSE", "Le paiement de la commande a été refusé.")

