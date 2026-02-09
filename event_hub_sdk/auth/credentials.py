from dotenv import load_dotenv
import os

load_dotenv()

CONNECTION_STRING = os.getenv('CONNECTION_STRING')
SCHEMA_GROUP_NAME = 'sc-schema-registry'
EVENT_HUB_NAME_SPACE="sc-event-hub4b1023d9"
EVENT_HUB_HOST_NAME = 'sc-event-hub4b1023d9.servicebus.windows.net'