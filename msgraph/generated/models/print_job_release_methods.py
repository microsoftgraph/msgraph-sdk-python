from enum import Enum

class PrintJobReleaseMethods(str, Enum):
    None_ = "none",
    Unknown = "unknown",
    Badge = "badge",
    Biometrics = "biometrics",
    UsernamePassword = "usernamePassword",
    UnknownFutureValue = "unknownFutureValue",

