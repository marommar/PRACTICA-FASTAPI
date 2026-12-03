from datetime import datetime
from pydantic import BaseModel, field_validator, model_validator


class Creartarea(BaseModel):
    titulo: str
    contenido: str
    fecha_vencimiento: datetime


    @field_validator("titulo", "contenido")
    def validar_vacio(cls, value):
        if not value.strip():
            raise ValueError("El campo no puede estar vacío.")
        return value

    
    @field_validator("fecha_vencimiento")
    def validar_fecha_vencimiento(cls, fecha_vencimiento):
        if fecha_vencimiento < datetime.now():
            raise ValueError("La fecha de vencimiento no puede ser anterior a la fecha actual.")
        return fecha_vencimiento

    @model_validator(mode="after")
    def contenido_distinto_del_titulo(cls, instance):
     if instance.titulo.strip().lower() == instance.contenido.strip().lower():
        raise ValueError("El contenido no puede ser igual al título.")
     return instance


   


    