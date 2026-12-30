
class PixelVaultError(Exception):
    """Base exception for PixelVault."""


class CapacityError(PixelVaultError):
    """Image does not have enough capacity."""


class InvalidHeaderError(PixelVaultError):
    """Image does not contain a valid PixelVault header."""


class IntegrityError(PixelVaultError):
    """Message is corrupted or decoding parameters are incorrect."""
