from dataclasses_avroschema import AvroModel
from pydantic import Field


class __SessionDetails(AvroModel):
    sensor_id: int = Field(
        description= "Unique identifier for IoT device."
    )
    event_time: str = Field(
        description="Time of measurement"
    )
    latitude: float = Field(
        "latitude of the sensor"
    )
    longitude: float = Field(
        "longitude of the sensor"
    )

class TrafficSchema(__SessionDetails):
    vechicle_count: int =Field(
        description= "total number of vechicle passed"
    )
    avg_measured_time: float = Field(
        description="Average seconds it took to travel the segment"
    )
    avg_speed: float = Field(
        description="the average seed of all cars in 5 min window"
    )



class PopulationSchame(__SessionDetails):
    ozone: int = Field(
        description= "ozone measurement in DU"
    )
    particullate_matter: int = Field(
        description="particullate mattter measurement in micrograms per cubic meter "
    )
    carbon_monoxide: int = Field(
        description= "carban monoxide measurement in micrograms per cubic meter"
    )
    nitrogen_dioxide: int = Field(
        description="Nitrogen dioxide measurement in micrograms per cubic meter"
    )


class WeatherSchema(AvroModel):
    event_time: str = Field(
        description="Time of measurement"
    )
    dew_point: float = Field(
        description= "dew point measurement"
    )
    humidity: float = Field(
        description="humidity measurement"
    )
    automsphere_pressure: float = Field(
        description="automsphere presser"
    )
    temperature: float = Field(
        description="temperature"
    )
    visibility: float = Field(
        description= "visibility in kilometers"
    )
    wind_direction: float = Field(
        description="wind direction in degrees"
    )
    wind_speed: float = Field(
        description="wind speed in Kilometers per hour (kph)"
    )


