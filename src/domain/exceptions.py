class DomainError(Exception):
    """Base para errores de negocio"""
    pass

class ValidationError(DomainError):
    """Error cuando un dato no es válido (ej. precio negativo)"""
    pass