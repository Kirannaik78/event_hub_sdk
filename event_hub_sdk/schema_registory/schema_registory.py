from azure.identity import DefaultAzureCredential
from azure.schemaregistry import SchemaRegistryClient
from event_hub_sdk.auth.credentials import CONNECTION_STRING, SCHEMA_GROUP_NAME, EVENT_HUB_HOST_NAME
from dataclasses_avroschema import AvroModel


def registory( schema_name: str, schema:AvroModel):
    """
    Registory schema to Schema registory.
    
    :param schema_name: name for the schema.
    :type schema_name: str
    :param schema: schema defination.
    :type schema: AvroModel
    """
    credential = DefaultAzureCredential()

    client = SchemaRegistryClient(endpoint=CONNECTION_STRING,fully_qualified_namespace=EVENT_HUB_HOST_NAME, credential=credential)

    schema_properties = client.register_schema(
        group_name=SCHEMA_GROUP_NAME,
        name=schema_name,
        definition=get_schema_string(schema),
        format='Avro'
    )
    print(f"Schema registered successfully! ID: {schema_properties.id}")
    print(f"Schema Name: {schema_properties.name}")


def get_schema_string(schema:AvroModel):
    """
    Convert AvroBaseModel to Schema string
    
    :param schema: AvroModel
    :type schema: AvroBaseModel
    """

    return schema.avro_schema()

    