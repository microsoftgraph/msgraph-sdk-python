from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .printer import Printer
    from .printer_base import PrinterBase
    from .printer_share import PrinterShare

from .printer_base import PrinterBase

@dataclass
class PullPrintPrinter(PrinterBase, Parsable):
    # The OdataType property
    odata_type: Optional[str] = "#microsoft.graph.pullPrintPrinter"
    # Indicates whether every printer in the tenant is automatically a member of this pull print printer. When true, the printers collection doesn't need to be managed explicitly.
    include_all_printers: Optional[bool] = None
    # The member printers at which print jobs sent to this pull print printer can be released. Use Add printer and Remove printer to manage explicit membership.
    printers: Optional[list[Printer]] = None
    # The date and time when the pull print printer was registered. Read-only. The timestamp type represents date and time information using ISO 8601 format and is always in UTC. For example, midnight UTC on Jan 1, 2024, is 2024-01-01T00:00:00Z.
    registered_date_time: Optional[datetime.datetime] = None
    # The printer shares that are associated with this pull print printer.
    shares: Optional[list[PrinterShare]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PullPrintPrinter:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PullPrintPrinter
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PullPrintPrinter()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .printer import Printer
        from .printer_base import PrinterBase
        from .printer_share import PrinterShare

        from .printer import Printer
        from .printer_base import PrinterBase
        from .printer_share import PrinterShare

        fields: dict[str, Callable[[Any], None]] = {
            "includeAllPrinters": lambda n : setattr(self, 'include_all_printers', n.get_bool_value()),
            "printers": lambda n : setattr(self, 'printers', n.get_collection_of_object_values(Printer)),
            "registeredDateTime": lambda n : setattr(self, 'registered_date_time', n.get_datetime_value()),
            "shares": lambda n : setattr(self, 'shares', n.get_collection_of_object_values(PrinterShare)),
        }
        super_fields = super().get_field_deserializers()
        fields.update(super_fields)
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        super().serialize(writer)
        writer.write_bool_value("includeAllPrinters", self.include_all_printers)
        writer.write_collection_of_object_values("printers", self.printers)
        writer.write_datetime_value("registeredDateTime", self.registered_date_time)
        writer.write_collection_of_object_values("shares", self.shares)
    

