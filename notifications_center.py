# -*- coding: utf-8 -*-
"""
Created on Fri Apr  3 14:01:05 2026

@author: arnau
"""

class NotificationCenter:
    def __init__(self):
        self.list_of_situations = {
            "COMMANDE" : [],
            "ALERTE" : [],
            "EXPEDITION":[],
            "PAIEMENT_REFUSE":[]
        }
    
    def add_channel(self,channel,situation):
        if situation in self.list_of_situations:
            self.list_of_situations[situation].append(channel)
            
    def trigger(self, situation, message):
        channel_to_sent = self.list_of_situations.get(situation, [])
        for channel in channel_to_sent:
            channel.send(message)
        