from datetime import datetime
from pydantic import BaseModel, field_validator, model_validator


class CrearTarea(BaseModel):
    titulo: str
    contenido: str
    fecha_vencimiento: datetime
    completada: bool = False

    @field_validator("titulo", "contenido")
    def validar_vacio(cls, value) -> str:
        if not value.strip():
            raise ValueError("El campo no puede estar vacío.")
        return value

    @field_validator("fecha_vencimiento")
    def validar_fecha_vencimiento(cls, fecha_vencimiento: datetime) -> datetime:
        fecha_sin_tz = fecha_vencimiento.replace(tzinfo=None)
        if fecha_sin_tz < datetime.now():
            raise ValueError("La fecha de vencimiento no puede ser anterior a la fecha actual.")
        return fecha_sin_tz

    @model_validator(mode="after")
    def contenido_distinto_del_titulo(cls, instance):
     if instance.titulo.strip().lower() == instance.contenido.strip().lower():
        raise ValueError("El contenido no puede ser igual al título.")
     return instance
    
    @field_validator("titulo", "contenido")
    def validar_palabras_prohibidas(cls, valor: str) -> str:
        palabras_prohibidas = ["tonto", "idiota", "estupido", "basura"]
        for palabra in palabras_prohibidas:
            if palabra in valor.lower():
                raise ValueError(f"El texto contiene una palabra no permitida: '{palabra}'.")
        return valor
    
    


   


    