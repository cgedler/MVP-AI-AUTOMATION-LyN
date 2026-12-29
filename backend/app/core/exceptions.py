"""
@brief Contiene utilidades centrales de exceptions.
@author Christopher Gedler
@version 1.0
"""
class ApplicationError(Exception):
    """
    @brief Representa el error específico ApplicationError.
    @author Christopher Gedler
    @version 1.0
    """
    def __init__(self, detail: str):
        """
        @brief Inicializa una instancia de ApplicationError.
        @param detail Valor asociado a detail.
        """
        super().__init__(detail)
        self.detail = detail


class NotFoundError(ApplicationError):
    """
    @brief Representa el error específico NotFoundError.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class ConflictError(ApplicationError):
    """
    @brief Representa el error específico ConflictError.
    @author Christopher Gedler
    @version 1.0
    """
    pass


class ValidationError(ApplicationError):
    """
    @brief Representa el error específico ValidationError.
    @author Christopher Gedler
    @version 1.0
    """
    pass
