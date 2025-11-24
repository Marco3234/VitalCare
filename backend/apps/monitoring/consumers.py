from channels.generic.websocket import AsyncWebsocketConsumer
import json

class MonitoringConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_group_name = 'monitoring_data'

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        wearable_id = text_data_json['wearable_id']
        heart_rate = text_data_json['heart_rate']
        blood_pressure = text_data_json['blood_pressure']
        oxygen_saturation = text_data_json['oxygen_saturation']

        # Process the received data and send alerts if necessary
        await self.process_data(wearable_id, heart_rate, blood_pressure, oxygen_saturation)

    async def process_data(self, wearable_id, heart_rate, blood_pressure, oxygen_saturation):
        # Here you would implement the logic to process the data
        # and send alerts based on the values received.
        # For now, we will just send the data back to the group.

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'monitoring_data',
                'wearable_id': wearable_id,
                'heart_rate': heart_rate,
                'blood_pressure': blood_pressure,
                'oxygen_saturation': oxygen_saturation
            }
        )

    async def monitoring_data(self, event):
        wearable_id = event['wearable_id']
        heart_rate = event['heart_rate']
        blood_pressure = event['blood_pressure']
        oxygen_saturation = event['oxygen_saturation']

        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'wearable_id': wearable_id,
            'heart_rate': heart_rate,
            'blood_pressure': blood_pressure,
            'oxygen_saturation': oxygen_saturation
        }))