# SNMP MIB module (CISCO-SCSI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SCSI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:02:04 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(AutonomousType,
 DisplayString,
 PhysAddress,
 RowPointer,
 RowStatus,
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "AutonomousType",
    "DisplayString",
    "PhysAddress",
    "RowPointer",
    "RowStatus",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoScsiMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95)
)
if mibBuilder.loadTexts:
    ciscoScsiMIB.setRevisions(
        ("2002-12-31 00:00",
         "2002-11-08 00:00",
         "2002-10-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoScsiMIB.setLastUpdated("200212310000Z")
if mibBuilder.loadTexts:
    ciscoScsiMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoScsiMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoScsiMIB.setDescription("The Cisco version of the SCSI MIB draft draft-ietf-ips-scsi-mib-03.txt from the IETF.")


# Types definitions


# TEXTUAL-CONVENTIONS



class ScsiLUNOrZero(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(2, 2),
        ValueSizeConstraint(8, 8),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention represents either a SCSI Logical Unit Number (LUN) or a zero-length string. Objects defined with this syntax must specify the meaning of the zero-length string. The format of a LUN is: - a zero-length octet string or - a string of two octets if the underlying transport protocol is SBP-3 or SPI-4 using data group transfers or - a string of eight octets for all other cases."


class ScsiIndexValue(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "A number greater than zero for administrative indices in a table."


class ScsiPortIndexValueOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the ScsiIndexValue convention. The latter defines a greater than zero value used to identify an index. This extension permits the additional value of zero and is applicable only to indices of SCSI port. The value zero is object-specific and must therefore be defined as part of the description of any object, which uses this syntax. Examples of the usage of zero might include situations where index was unknown, or when none or all indices need to be referenced."


class ScsiIndexValueOrZero(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is an extension of the ScsiIndexValue convention. The latter defines a greater than zero value used to identify an index. This extension permits the additional value of zero. The value zero is object-specific and must therefore be defined as part of the description of any object, which uses this syntax. Examples of the usage of zero might include situations where index was unknown, or when none or all indices need to be referenced."


class ScsiIdentifier(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(1, 1),
        ValueSizeConstraint(2, 2),
        ValueSizeConstraint(3, 3),
        ValueSizeConstraint(11, 11),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(256, 256),
        ValueSizeConstraint(258, 258),
        ValueSizeConstraint(262, 262),
    )

    if mibBuilder.loadTexts:
        description = "Denotes a generic SCSI device or port identifier. The format depends on the transport used: - SPI: only bits:0-3 for a port identifier (LSB is 0 and MSB is 3) - SPI: identifier of a device is a null-length octet string. - FCP: 3 bytes for a port identifier - FCP: identifier of a device is a null-length octet string. - SRP: 16 bytes identifier for a port. - SRP: identifier of a device is a null-length octet string. - iSCSI: 256 bytes for a device identifier. - iSCSI: 258 bytes for a target port. - iSCSI: 262 bytes for an initiator port. - SBP: identifier of a device is a null-length octet string. - SBP: 2 bytes for an initiator port identifier. - SBP: 11 bytes for a target port identifier. "


class ScsiName(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
        ValueSizeConstraint(11, 11),
        ValueSizeConstraint(16, 16),
        ValueSizeConstraint(256, 256),
        ValueSizeConstraint(258, 258),
        ValueSizeConstraint(262, 262),
    )

    if mibBuilder.loadTexts:
        description = "Denotes a generic SCSI device or port name. The format depends on the transport used: - SPI: name of a device or a port is a null-length octet string. - FCP: 8 bytes for a port name. - FCP: name of a device is a null-length octet string. - SRP: 16 bytes name for a port. - SRP: name of a device is a null-length octet string. - iSCSI: 256 bytes for a device name. - iSCSI: 258 bytes for a target port. - iSCSI: 262 bytes for an initiator port. - SBP: name of a device is a null-length octet string. - SBP: 8 bytes for an initiator port name. - SBP: 11 bytes for a target port name. "


class ScsiNameIdOrZero(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention represents either the SCSI name of a logical unit or a zero-length string. Objects defined with this syntax must specify the meaning of the zero-length string. The format of the name of a LU is: - a zero-length octet string or - a string of eight octets."


class ScsiDeviceOrPort(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("device", 1),
          ("port", 2),
          ("other", 3))
    )

    if mibBuilder.loadTexts:
        description = "This type allows to decide if some configuration is applicable to a port or to a device."


class ScsiIdCodeSet(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention specifies the code set in use with this identifier. The format is the same as contained in the identifier's Identification Descriptor within the Logical Unit's Device Identification Page."
    if mibBuilder.loadTexts:
        reference = " ANSI - SCSI Primary Commands - 2 (SPC-2), Revision 20, 18 July 2001 Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]"


class ScsiIdAssociation(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention specifies what the identifier is associated with (e.g, with the addressed physical/logical device or with a particular port). The format is the same as contained in the identifier's Identification Descriptor within the Logical Unit's Device Identification Page."
    if mibBuilder.loadTexts:
        reference = " ANSI - SCSI Primary Commands - 2 (SPC-2), Revision 20, 18 July 2001 - Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]"


class ScsiIdType(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 15),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention specifies the type of the identifier. The format is the same as contained in the identifier's Identification Descriptor within the Logical Unit's Device Identification Page."
    if mibBuilder.loadTexts:
        reference = " ANSI - SCSI Primary Commands - 2 (SPC-2), Revision 20, Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]"


class ScsiIdValue(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention represents an identifier. The objects of type ScsiIdCodeSet, ScsIdAssociation, ScsiIdType, define together the format. The format is the same as contained in the identifier's Identification Descriptor within the Logical Unit's Device Identification Page."
    if mibBuilder.loadTexts:
        reference = " ANSI - SCSI Primary Commands - 2 (SPC-2), Revision 20, 18 July 2001 - Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]"


class HrSWInstalledIndexOrZero(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "The index value for a software module's row in the Host Resources MIB's hrSWInstalledTable. A zero value indicates that no row in the hrSWInstalledTable is applicable."
    if mibBuilder.loadTexts:
        reference = "hrSWInstalledTable is defined in the Host Resources MIB, RFC 2790."


# MIB Managed Objects in the order of their OIDs

_CiscoScsiObjects_ObjectIdentity = ObjectIdentity
ciscoScsiObjects = _CiscoScsiObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1)
)
_CiscoScsiTransportTypes_ObjectIdentity = ObjectIdentity
ciscoScsiTransportTypes = _CiscoScsiTransportTypes_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 1)
)
_CiscoScsiTranportOther_ObjectIdentity = ObjectIdentity
ciscoScsiTranportOther = _CiscoScsiTranportOther_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 1, 1)
)
_CiscoScsiTranportSPI_ObjectIdentity = ObjectIdentity
ciscoScsiTranportSPI = _CiscoScsiTranportSPI_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 1, 2)
)
_CiscoScsiTransportFCP_ObjectIdentity = ObjectIdentity
ciscoScsiTransportFCP = _CiscoScsiTransportFCP_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 1, 3)
)
_CiscoScsiTransportSRP_ObjectIdentity = ObjectIdentity
ciscoScsiTransportSRP = _CiscoScsiTransportSRP_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 1, 4)
)
_CiscoScsiTransportISCSI_ObjectIdentity = ObjectIdentity
ciscoScsiTransportISCSI = _CiscoScsiTransportISCSI_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 1, 5)
)
_CiscoScsiTransportSBP_ObjectIdentity = ObjectIdentity
ciscoScsiTransportSBP = _CiscoScsiTransportSBP_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 1, 6)
)
_CiscoScsiGeneral_ObjectIdentity = ObjectIdentity
ciscoScsiGeneral = _CiscoScsiGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2)
)
_CiscoScsiInstanceTable_Object = MibTable
ciscoScsiInstanceTable = _CiscoScsiInstanceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ciscoScsiInstanceTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInstanceTable.setDescription("A list of SCSI instances present on the system. The SCSI Instance is the top-level entity, to which everything else belongs. An SNMP agent could represent more than one instance if it represents either a stack of devices, or virtual partitions of a larger device, or a host running multiple SCSI implementations from different vendors.")
_CiscoScsiInstanceEntry_Object = MibTableRow
ciscoScsiInstanceEntry = _CiscoScsiInstanceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 1, 1)
)
ciscoScsiInstanceEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiInstanceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInstanceEntry.setDescription("An entry (row) containing management information applicable to a particular SCSI instance.")
_CiscoScsiInstIndex_Type = ScsiIndexValue
_CiscoScsiInstIndex_Object = MibTableColumn
ciscoScsiInstIndex = _CiscoScsiInstIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 1, 1, 1),
    _CiscoScsiInstIndex_Type()
)
ciscoScsiInstIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiInstIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInstIndex.setDescription("An arbitrary integer used to uniquely identify a particular SCSI instance.")


class _CiscoScsiInstAlias_Type(SnmpAdminString):
    """Custom type ciscoScsiInstAlias based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_CiscoScsiInstAlias_Type.__name__ = "SnmpAdminString"
_CiscoScsiInstAlias_Object = MibTableColumn
ciscoScsiInstAlias = _CiscoScsiInstAlias_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 1, 1, 2),
    _CiscoScsiInstAlias_Type()
)
ciscoScsiInstAlias.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoScsiInstAlias.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInstAlias.setDescription("An administrative string, configured by the administrator to the usage of the administrator. Can be a zero-length string.")
_CiscoScsiInstSoftwareIndex_Type = HrSWInstalledIndexOrZero
_CiscoScsiInstSoftwareIndex_Object = MibTableColumn
ciscoScsiInstSoftwareIndex = _CiscoScsiInstSoftwareIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 1, 1, 3),
    _CiscoScsiInstSoftwareIndex_Type()
)
ciscoScsiInstSoftwareIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiInstSoftwareIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInstSoftwareIndex.setDescription("The index in the hrSWInstalledTable of RFC 2790 corresponding to this software entity. It is equal to zero if there is no reference in the hrSWInstalledTable.")


class _CiscoScsiInstVendorVersion_Type(SnmpAdminString):
    """Custom type ciscoScsiInstVendorVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_CiscoScsiInstVendorVersion_Type.__name__ = "SnmpAdminString"
_CiscoScsiInstVendorVersion_Object = MibTableColumn
ciscoScsiInstVendorVersion = _CiscoScsiInstVendorVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 1, 1, 4),
    _CiscoScsiInstVendorVersion_Type()
)
ciscoScsiInstVendorVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiInstVendorVersion.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInstVendorVersion.setDescription("A text string set by the manufacturer describing the version of this instance. The format of this string is determined solely by the manufacturer, and is for informational purposes only. It is unrelated to the SCSI specification version numbers.")


class _CiscoScsiInstNotifEnable_Type(TruthValue):
    """Custom type ciscoScsiInstNotifEnable based on TruthValue"""
    defaultValue = 1


_CiscoScsiInstNotifEnable_Type.__name__ = "TruthValue"
_CiscoScsiInstNotifEnable_Object = MibTableColumn
ciscoScsiInstNotifEnable = _CiscoScsiInstNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 1, 1, 5),
    _CiscoScsiInstNotifEnable_Type()
)
ciscoScsiInstNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoScsiInstNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInstNotifEnable.setDescription("This object allows to enable/disable sending notifications.")
_CiscoScsiDeviceTable_Object = MibTable
ciscoScsiDeviceTable = _CiscoScsiDeviceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 2)
)
if mibBuilder.loadTexts:
    ciscoScsiDeviceTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDeviceTable.setDescription("A list of SCSI Devices present on the system.")
_CiscoScsiDeviceEntry_Object = MibTableRow
ciscoScsiDeviceEntry = _CiscoScsiDeviceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 2, 1)
)
ciscoScsiDeviceEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiDeviceEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDeviceEntry.setDescription("An entry (row) containing management information applicable to a particular SCSI Device included in this SCSI manageable instance.")
_CiscoScsiDeviceIndex_Type = ScsiIndexValue
_CiscoScsiDeviceIndex_Object = MibTableColumn
ciscoScsiDeviceIndex = _CiscoScsiDeviceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 2, 1, 1),
    _CiscoScsiDeviceIndex_Type()
)
ciscoScsiDeviceIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiDeviceIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDeviceIndex.setDescription("An arbitrary integer used to uniquely identify a particular device.")


class _CiscoScsiDeviceAlias_Type(SnmpAdminString):
    """Custom type ciscoScsiDeviceAlias based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_CiscoScsiDeviceAlias_Type.__name__ = "SnmpAdminString"
_CiscoScsiDeviceAlias_Object = MibTableColumn
ciscoScsiDeviceAlias = _CiscoScsiDeviceAlias_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 2, 1, 2),
    _CiscoScsiDeviceAlias_Type()
)
ciscoScsiDeviceAlias.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoScsiDeviceAlias.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDeviceAlias.setDescription("An admistrative name for this device. May be empty.")


class _CiscoScsiDeviceRole_Type(Bits):
    """Custom type ciscoScsiDeviceRole based on Bits"""
    namedValues = NamedValues(
        *(("target", 0),
          ("initiator", 1))
    )

_CiscoScsiDeviceRole_Type.__name__ = "Bits"
_CiscoScsiDeviceRole_Object = MibTableColumn
ciscoScsiDeviceRole = _CiscoScsiDeviceRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 2, 1, 3),
    _CiscoScsiDeviceRole_Type()
)
ciscoScsiDeviceRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDeviceRole.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDeviceRole.setDescription("Is this device acting as an initiator, or as a target or as both.")
_CiscoScsiDevicePortNumber_Type = Unsigned32
_CiscoScsiDevicePortNumber_Object = MibTableColumn
ciscoScsiDevicePortNumber = _CiscoScsiDevicePortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 2, 1, 4),
    _CiscoScsiDevicePortNumber_Type()
)
ciscoScsiDevicePortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDevicePortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDevicePortNumber.setDescription("The number of ports contained in this device.")
_CiscoScsiDeviceResets_Type = Counter32
_CiscoScsiDeviceResets_Object = MibTableColumn
ciscoScsiDeviceResets = _CiscoScsiDeviceResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 2, 1, 5),
    _CiscoScsiDeviceResets_Type()
)
ciscoScsiDeviceResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDeviceResets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDeviceResets.setDescription("This object represents the number of times that this device has reset.")
_CiscoScsiPortTable_Object = MibTable
ciscoScsiPortTable = _CiscoScsiPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 3)
)
if mibBuilder.loadTexts:
    ciscoScsiPortTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiPortTable.setDescription("A list of SCSI Ports for each SCSI device in each instance.")
_CiscoScsiPortEntry_Object = MibTableRow
ciscoScsiPortEntry = _CiscoScsiPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 3, 1)
)
ciscoScsiPortEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiPortIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiPortEntry.setDescription("An entry (row) containing management information applicable to a particular SCSI port of a particular SCSI device in a particular SCSI instance.")
_CiscoScsiPortIndex_Type = ScsiIndexValue
_CiscoScsiPortIndex_Object = MibTableColumn
ciscoScsiPortIndex = _CiscoScsiPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 3, 1, 1),
    _CiscoScsiPortIndex_Type()
)
ciscoScsiPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiPortIndex.setDescription("An arbitrary integer used to uniquely identify a particular port.")


class _CiscoScsiPortRole_Type(Bits):
    """Custom type ciscoScsiPortRole based on Bits"""
    namedValues = NamedValues(
        *(("target", 0),
          ("initiator", 1))
    )

_CiscoScsiPortRole_Type.__name__ = "Bits"
_CiscoScsiPortRole_Object = MibTableColumn
ciscoScsiPortRole = _CiscoScsiPortRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 3, 1, 2),
    _CiscoScsiPortRole_Type()
)
ciscoScsiPortRole.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiPortRole.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiPortRole.setDescription("This object indicated whther this port is acting as an initiator, or as a target or as both.")
_CiscoScsiPortTrnsptPtr_Type = RowPointer
_CiscoScsiPortTrnsptPtr_Object = MibTableColumn
ciscoScsiPortTrnsptPtr = _CiscoScsiPortTrnsptPtr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 3, 1, 3),
    _CiscoScsiPortTrnsptPtr_Type()
)
ciscoScsiPortTrnsptPtr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiPortTrnsptPtr.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiPortTrnsptPtr.setDescription("This object is the index of the corresponding transport definition in the ciscoScsiTrnsptTable")
_CiscoScsiPortBusyStatuses_Type = Counter32
_CiscoScsiPortBusyStatuses_Object = MibTableColumn
ciscoScsiPortBusyStatuses = _CiscoScsiPortBusyStatuses_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 3, 1, 4),
    _CiscoScsiPortBusyStatuses_Type()
)
ciscoScsiPortBusyStatuses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiPortBusyStatuses.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiPortBusyStatuses.setDescription("This object represents the number of port busy status sent or received by this port. Note: Initiator ports only receive busy status and target ports only send busy status.")
_CiscoScsiTrnsptTable_Object = MibTable
ciscoScsiTrnsptTable = _CiscoScsiTrnsptTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 5)
)
if mibBuilder.loadTexts:
    ciscoScsiTrnsptTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptTable.setDescription("This table contains a list of transports in use with each SCSI device.")
_CiscoScsiTrnsptEntry_Object = MibTableRow
ciscoScsiTrnsptEntry = _CiscoScsiTrnsptEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 5, 1)
)
ciscoScsiTrnsptEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiTrnsptIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiTrnsptEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptEntry.setDescription("An entry (row) containing parameters applicable to a transport used by a particular initiator device of a particular SCSI manageable instance.")
_CiscoScsiTrnsptIndex_Type = ScsiIndexValue
_CiscoScsiTrnsptIndex_Object = MibTableColumn
ciscoScsiTrnsptIndex = _CiscoScsiTrnsptIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 5, 1, 1),
    _CiscoScsiTrnsptIndex_Type()
)
ciscoScsiTrnsptIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptIndex.setDescription("An administrative integer used to uniquely identify a particular transport.")
_CiscoScsiTrnsptType_Type = AutonomousType
_CiscoScsiTrnsptType_Object = MibTableColumn
ciscoScsiTrnsptType = _CiscoScsiTrnsptType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 5, 1, 2),
    _CiscoScsiTrnsptType_Type()
)
ciscoScsiTrnsptType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptType.setDescription("The type of transport for this particular transport.")
_CiscoScsiTrnsptPointer_Type = RowPointer
_CiscoScsiTrnsptPointer_Object = MibTableColumn
ciscoScsiTrnsptPointer = _CiscoScsiTrnsptPointer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 5, 1, 3),
    _CiscoScsiTrnsptPointer_Type()
)
ciscoScsiTrnsptPointer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptPointer.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptPointer.setDescription("A pointer to a conceptual row in a 'transport' MIB allowing a manager to get useful information for the transport described by this entry. For example, if the transport of this device is iSCSI, this object will point to the iSCSI Instance of the iSCSI MIB. If there is no MIB for this transport, this object has the value 0.0.")
_CiscoScsiTrnsptDevName_Type = ScsiName
_CiscoScsiTrnsptDevName_Object = MibTableColumn
ciscoScsiTrnsptDevName = _CiscoScsiTrnsptDevName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 2, 5, 1, 4),
    _CiscoScsiTrnsptDevName_Type()
)
ciscoScsiTrnsptDevName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptDevName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTrnsptDevName.setDescription("The name of this device in one of the format(s) appropriate for this type of transport.")
_CiscoScsiInitiator_ObjectIdentity = ObjectIdentity
ciscoScsiInitiator = _CiscoScsiInitiator_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3)
)
_CiscoScsiIntrDevTable_Object = MibTable
ciscoScsiIntrDevTable = _CiscoScsiIntrDevTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoScsiIntrDevTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrDevTable.setDescription("This table contains information for each local initiator device.")
_CiscoScsiIntrDevEntry_Object = MibTableRow
ciscoScsiIntrDevEntry = _CiscoScsiIntrDevEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 1, 1)
)
ciscoScsiIntrDevEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiIntrDevEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrDevEntry.setDescription("An entry (row) containing information applicable to an initiator device.")


class _CiscoScsiIntrDevAccMode_Type(Integer32):
    """Custom type ciscoScsiIntrDevAccMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("autoEnable", 2),
          ("manualEnable", 3))
    )


_CiscoScsiIntrDevAccMode_Type.__name__ = "Integer32"
_CiscoScsiIntrDevAccMode_Object = MibTableColumn
ciscoScsiIntrDevAccMode = _CiscoScsiIntrDevAccMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 1, 1, 1),
    _CiscoScsiIntrDevAccMode_Type()
)
ciscoScsiIntrDevAccMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciscoScsiIntrDevAccMode.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrDevAccMode.setDescription("This object controls whether a discovered target is immediately authorized or not: - autoEnable(2) means that when an initiator discovers a target, it can use it immediately, - manualEnable(3) means that the initiator must wait for an operator to set ciscoScsiIntrDscTgtDiscovered = true before it is authorized.")
_CiscoScsiIntrDevOutResets_Type = Counter32
_CiscoScsiIntrDevOutResets_Object = MibTableColumn
ciscoScsiIntrDevOutResets = _CiscoScsiIntrDevOutResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 1, 1, 2),
    _CiscoScsiIntrDevOutResets_Type()
)
ciscoScsiIntrDevOutResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiIntrDevOutResets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrDevOutResets.setDescription("Number of resets sent by this initiator device since the local agent's last re-initialization.")
_CiscoScsiIntrPrtTable_Object = MibTable
ciscoScsiIntrPrtTable = _CiscoScsiIntrPrtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 3)
)
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtTable.setDescription("This table contains all the initiator ports of each SCSI Initiator or Target/Initiator device.")
_CiscoScsiIntrPrtEntry_Object = MibTableRow
ciscoScsiIntrPrtEntry = _CiscoScsiIntrPrtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 3, 1)
)
ciscoScsiIntrPrtEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiPortIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtEntry.setDescription("An entry (row) containing information applicable to the particular initiator port. ")
_CiscoScsiIntrPrtName_Type = ScsiName
_CiscoScsiIntrPrtName_Object = MibTableColumn
ciscoScsiIntrPrtName = _CiscoScsiIntrPrtName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 3, 1, 1),
    _CiscoScsiIntrPrtName_Type()
)
ciscoScsiIntrPrtName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtName.setDescription("The name of the port assigned for use by the SCSI protocol. The format will depend of the type of transport this port is using.")
_CiscoScsiIntrPrtIdentifier_Type = ScsiIdentifier
_CiscoScsiIntrPrtIdentifier_Object = MibTableColumn
ciscoScsiIntrPrtIdentifier = _CiscoScsiIntrPrtIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 3, 1, 2),
    _CiscoScsiIntrPrtIdentifier_Type()
)
ciscoScsiIntrPrtIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtIdentifier.setDescription("The identifier of the port in one of the format(s) appropriate for the type of transport in use.")
_CiscoScsiIntrPrtOutCommands_Type = Counter32
_CiscoScsiIntrPrtOutCommands_Object = MibTableColumn
ciscoScsiIntrPrtOutCommands = _CiscoScsiIntrPrtOutCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 3, 1, 3),
    _CiscoScsiIntrPrtOutCommands_Type()
)
ciscoScsiIntrPrtOutCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtOutCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtOutCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtOutCommands.setDescription("This object represents the number of commands sent by this initiator.")
_CiscoScsiIntrPrtWrMegaBytes_Type = Counter32
_CiscoScsiIntrPrtWrMegaBytes_Object = MibTableColumn
ciscoScsiIntrPrtWrMegaBytes = _CiscoScsiIntrPrtWrMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 3, 1, 4),
    _CiscoScsiIntrPrtWrMegaBytes_Type()
)
ciscoScsiIntrPrtWrMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtWrMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtWrMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtWrMegaBytes.setDescription("This object represents the amount of data in Megabytes sent by this initiator.")
_CiscoScsiIntrPrtReadMegaBytes_Type = Counter32
_CiscoScsiIntrPrtReadMegaBytes_Object = MibTableColumn
ciscoScsiIntrPrtReadMegaBytes = _CiscoScsiIntrPrtReadMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 3, 1, 5),
    _CiscoScsiIntrPrtReadMegaBytes_Type()
)
ciscoScsiIntrPrtReadMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtReadMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtReadMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtReadMegaBytes.setDescription("This object represents the amount of data in Megabytes received by this initiator.")
_CiscoScsiIntrPrtHSOutCommands_Type = Counter64
_CiscoScsiIntrPrtHSOutCommands_Object = MibTableColumn
ciscoScsiIntrPrtHSOutCommands = _CiscoScsiIntrPrtHSOutCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 3, 1, 6),
    _CiscoScsiIntrPrtHSOutCommands_Type()
)
ciscoScsiIntrPrtHSOutCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtHSOutCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtHSOutCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiIntrPrtHSOutCommands.setDescription("This object represents the number of commands sent by this initiator device. This object provides support for systems which can quickly generate lots of commands because they run at high speed.")
_CiscoScsiRemoteTarget_ObjectIdentity = ObjectIdentity
ciscoScsiRemoteTarget = _CiscoScsiRemoteTarget_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4)
)
_CiscoScsiDscTgtTable_Object = MibTable
ciscoScsiDscTgtTable = _CiscoScsiDscTgtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1)
)
if mibBuilder.loadTexts:
    ciscoScsiDscTgtTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtTable.setDescription("This table includes all the remote (not in the local system) target ports that are authorized to attach to each local initiator port of this SCSI instance.")
_CiscoScsiDscTgtEntry_Object = MibTableRow
ciscoScsiDscTgtEntry = _CiscoScsiDscTgtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1)
)
ciscoScsiDscTgtEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDscTgtIntrPortIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDscTgtIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiDscTgtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtEntry.setDescription("An entry (row)represents a remote target port or device authorized to attach the local initiator device corresponding to the ciscoScsiDeviceIndex or the local initiator port ciscoScsiPortIndexOrZero. ")
_CiscoScsiDscTgtIntrPortIndex_Type = ScsiPortIndexValueOrZero
_CiscoScsiDscTgtIntrPortIndex_Object = MibTableColumn
ciscoScsiDscTgtIntrPortIndex = _CiscoScsiDscTgtIntrPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 1),
    _CiscoScsiDscTgtIntrPortIndex_Type()
)
ciscoScsiDscTgtIntrPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtIntrPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtIntrPortIndex.setDescription("This object is: - the index of the local scsi initiator port, - or zero, if this entry refers to the local device and therefore refers to all the local initiator ports.")
_CiscoScsiDscTgtIndex_Type = ScsiIndexValue
_CiscoScsiDscTgtIndex_Object = MibTableColumn
ciscoScsiDscTgtIndex = _CiscoScsiDscTgtIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 2),
    _CiscoScsiDscTgtIndex_Type()
)
ciscoScsiDscTgtIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtIndex.setDescription("This object is an administrative integer used to uniquely identify a particular authorized target. (Authorized to attach to this initiator device or port.)")
_CiscoScsiDscTgtDevOrPort_Type = ScsiDeviceOrPort
_CiscoScsiDscTgtDevOrPort_Object = MibTableColumn
ciscoScsiDscTgtDevOrPort = _CiscoScsiDscTgtDevOrPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 3),
    _CiscoScsiDscTgtDevOrPort_Type()
)
ciscoScsiDscTgtDevOrPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtDevOrPort.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtDevOrPort.setDescription("This object specifies if this entry refers to a remote target port or remote target device.")
_CiscoScsiDscTgtName_Type = ScsiName
_CiscoScsiDscTgtName_Object = MibTableColumn
ciscoScsiDscTgtName = _CiscoScsiDscTgtName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 4),
    _CiscoScsiDscTgtName_Type()
)
ciscoScsiDscTgtName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtName.setDescription("The name of this authorized/discovered target device or port.")


class _CiscoScsiDscTgtConfigured_Type(TruthValue):
    """Custom type ciscoScsiDscTgtConfigured based on TruthValue"""
    defaultValue = 1


_CiscoScsiDscTgtConfigured_Type.__name__ = "TruthValue"
_CiscoScsiDscTgtConfigured_Object = MibTableColumn
ciscoScsiDscTgtConfigured = _CiscoScsiDscTgtConfigured_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 5),
    _CiscoScsiDscTgtConfigured_Type()
)
ciscoScsiDscTgtConfigured.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtConfigured.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtConfigured.setDescription("This object means: true(1): this entry has been configured by an administrator false(2): this entry has been added from other source. An administrator can switch this value from false to true.")
_CiscoScsiDscTgtDiscovered_Type = TruthValue
_CiscoScsiDscTgtDiscovered_Object = MibTableColumn
ciscoScsiDscTgtDiscovered = _CiscoScsiDscTgtDiscovered_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 6),
    _CiscoScsiDscTgtDiscovered_Type()
)
ciscoScsiDscTgtDiscovered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtDiscovered.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtDiscovered.setDescription("This object means: true(1): this entry has been discovered by the SCSI instance. false(2): this entry has been added from other source. This entry is read-only because an administrator cannot change it. Note that it is an implementation issue to decide how long to retain a row with configured=false, as and when the target is no longer visible/accessible to the local initiator.")
_CiscoScsiDscTgtInCommands_Type = Counter32
_CiscoScsiDscTgtInCommands_Object = MibTableColumn
ciscoScsiDscTgtInCommands = _CiscoScsiDscTgtInCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 7),
    _CiscoScsiDscTgtInCommands_Type()
)
ciscoScsiDscTgtInCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtInCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtInCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtInCommands.setDescription("This object represents the number of commands received by this target port or device.")
_CiscoScsiDscTgtWrMegaBytes_Type = Counter32
_CiscoScsiDscTgtWrMegaBytes_Object = MibTableColumn
ciscoScsiDscTgtWrMegaBytes = _CiscoScsiDscTgtWrMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 8),
    _CiscoScsiDscTgtWrMegaBytes_Type()
)
ciscoScsiDscTgtWrMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtWrMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtWrMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtWrMegaBytes.setDescription("This object represents the amount of data in Megabytes written by this target port or device.")
_CiscoScsiDscTgtReadMegaBytes_Type = Counter32
_CiscoScsiDscTgtReadMegaBytes_Object = MibTableColumn
ciscoScsiDscTgtReadMegaBytes = _CiscoScsiDscTgtReadMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 9),
    _CiscoScsiDscTgtReadMegaBytes_Type()
)
ciscoScsiDscTgtReadMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtReadMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtReadMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtReadMegaBytes.setDescription("This object represents the amount of data in Megabytes read by this target port or device.")
_CiscoScsiDscTgtHSInCommands_Type = Counter64
_CiscoScsiDscTgtHSInCommands_Object = MibTableColumn
ciscoScsiDscTgtHSInCommands = _CiscoScsiDscTgtHSInCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 10),
    _CiscoScsiDscTgtHSInCommands_Type()
)
ciscoScsiDscTgtHSInCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtHSInCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtHSInCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtHSInCommands.setDescription("This object represents the number of commands received by this target port or device. This object provides support for systems which can quickly generate lots of commands because they run at high speed.")
_CiscoScsiDscTgtLastCreation_Type = TimeStamp
_CiscoScsiDscTgtLastCreation_Object = MibTableColumn
ciscoScsiDscTgtLastCreation = _CiscoScsiDscTgtLastCreation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 11),
    _CiscoScsiDscTgtLastCreation_Type()
)
ciscoScsiDscTgtLastCreation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtLastCreation.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtLastCreation.setDescription("This object represents the value of sysUpTime when this row was created.")
_CiscoScsiDscTgtRowStatus_Type = RowStatus
_CiscoScsiDscTgtRowStatus_Object = MibTableColumn
ciscoScsiDscTgtRowStatus = _CiscoScsiDscTgtRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 1, 1, 12),
    _CiscoScsiDscTgtRowStatus_Type()
)
ciscoScsiDscTgtRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscTgtRowStatus.setDescription("This object allows to configure dynamically a new entry in this table via SNMP or eventually delete it. An administrator is not allowed to delete an entry where the object ciscoScsiIntrDscTgtDiscovered is equal to true.")
_CiscoScsiDscLunTable_Object = MibTable
ciscoScsiDscLunTable = _CiscoScsiDscLunTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 2)
)
if mibBuilder.loadTexts:
    ciscoScsiDscLunTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunTable.setDescription("This table includes all the remote (not in the local system) LUNS discovered via each local initiator port of each SCSI instance.")
_CiscoScsiDscLunEntry_Object = MibTableRow
ciscoScsiDscLunEntry = _CiscoScsiDscLunEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 2, 1)
)
ciscoScsiDscLunEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDscTgtIntrPortIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDscTgtIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDscLunIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiDscLunEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunEntry.setDescription("An entry (row) represents a LUN discovered by the local initiator device or by the local initiator port.")
_CiscoScsiDscLunIndex_Type = ScsiIndexValue
_CiscoScsiDscLunIndex_Object = MibTableColumn
ciscoScsiDscLunIndex = _CiscoScsiDscLunIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 2, 1, 1),
    _CiscoScsiDscLunIndex_Type()
)
ciscoScsiDscLunIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIndex.setDescription("This object is an administrative integer used to uniquely identify a particular LUN discovered by a particular scsi initiator port or device. This index will point to an entry for this LUN in the ciscoScsiDscLunIdTable.")
_CiscoScsiDscLunLun_Type = ScsiLUNOrZero
_CiscoScsiDscLunLun_Object = MibTableColumn
ciscoScsiDscLunLun = _CiscoScsiDscLunLun_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 2, 1, 2),
    _CiscoScsiDscLunLun_Type()
)
ciscoScsiDscLunLun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscLunLun.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunLun.setDescription("This object is the actual value of the LUN of the discovered logical unit.")
_CiscoScsiDscLunIdTable_Object = MibTable
ciscoScsiDscLunIdTable = _CiscoScsiDscLunIdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 3)
)
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdTable.setDescription("This table includes all the remote (not in the local system) LU Identifier discovered via each local initiator port or device of this SCSI instance.")
_CiscoScsiDscLunIdEntry_Object = MibTableRow
ciscoScsiDscLunIdEntry = _CiscoScsiDscLunIdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 3, 1)
)
ciscoScsiDscLunIdEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDscTgtIntrPortIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDscTgtIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDscLunIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDscLunIdIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdEntry.setDescription("An entry (row) represents a LU Identifier discovered by each SCSI initiator device or port.")
_CiscoScsiDscLunIdIndex_Type = ScsiIndexValue
_CiscoScsiDscLunIdIndex_Object = MibTableColumn
ciscoScsiDscLunIdIndex = _CiscoScsiDscLunIdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 3, 1, 1),
    _CiscoScsiDscLunIdIndex_Type()
)
ciscoScsiDscLunIdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdIndex.setDescription("This object is an administrative integer used to uniquely identify a particular LUN Identifier discovered by each scsi initiator device or port.")
_CiscoScsiDscLunIdCodeSet_Type = ScsiIdCodeSet
_CiscoScsiDscLunIdCodeSet_Object = MibTableColumn
ciscoScsiDscLunIdCodeSet = _CiscoScsiDscLunIdCodeSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 3, 1, 2),
    _CiscoScsiDscLunIdCodeSet_Type()
)
ciscoScsiDscLunIdCodeSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdCodeSet.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdCodeSet.setReference(" ANSI - SCSI Primary Commands - 2 (SPC-2),Revision 20, Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16] ")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdCodeSet.setDescription("This object determines the code set in use for this identifier as specified by the ANSI-SCSI Primary Commands -2 document; the code set can be binary or ascii.")
_CiscoScsiDscLunIdAssociation_Type = ScsiIdAssociation
_CiscoScsiDscLunIdAssociation_Object = MibTableColumn
ciscoScsiDscLunIdAssociation = _CiscoScsiDscLunIdAssociation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 3, 1, 3),
    _CiscoScsiDscLunIdAssociation_Type()
)
ciscoScsiDscLunIdAssociation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdAssociation.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdAssociation.setReference(" ANSI - SCSI Primary Commands - 2 (SPC-2), Revision 20, Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdAssociation.setDescription("This value means that the identifier is associated with the addressed physical or logical device or that the identifier is associated with the port that received the request.")
_CiscoScsiDscLunIdType_Type = ScsiIdType
_CiscoScsiDscLunIdType_Object = MibTableColumn
ciscoScsiDscLunIdType = _CiscoScsiDscLunIdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 3, 1, 4),
    _CiscoScsiDscLunIdType_Type()
)
ciscoScsiDscLunIdType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdType.setReference(" ANSI - SCSI Primary Commands - 2 (SPC-2), Revision 20, Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16] ")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdType.setDescription("This object defines the type of LU Identifier used for this identifier and indicates the format of scsiLUIdValue.")
_CiscoScsiDscLunIdValue_Type = ScsiIdValue
_CiscoScsiDscLunIdValue_Object = MibTableColumn
ciscoScsiDscLunIdValue = _CiscoScsiDscLunIdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 3, 1, 5),
    _CiscoScsiDscLunIdValue_Type()
)
ciscoScsiDscLunIdValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdValue.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdValue.setReference(" ANSI - SCSI Primary Commands - 2 (SPC-2), Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]")
if mibBuilder.loadTexts:
    ciscoScsiDscLunIdValue.setDescription("The actual value of this identifier. The format is defined by the objects ciscoScsiIntrDscLunIdCodeSet, ciscoScsiIntrDscLunIdAssoc, ciscoScsiIntrDscLunIdType.")
_CiscoScsiAttTgtPortTable_Object = MibTable
ciscoScsiAttTgtPortTable = _CiscoScsiAttTgtPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 6)
)
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortTable.setDescription("This table includes all the remote (not in the local system) target ports that are currently attached to each local initiator port of this SCSI instance.")
_CiscoScsiAttTgtPortEntry_Object = MibTableRow
ciscoScsiAttTgtPortEntry = _CiscoScsiAttTgtPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 6, 1)
)
ciscoScsiAttTgtPortEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiPortIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiAttTgtPortIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortEntry.setDescription("An entry (row) represents a remote target port currently attached to the local initiator port corresponding to the ciscoScsiPortIndex.")
_CiscoScsiAttTgtPortIndex_Type = ScsiIndexValue
_CiscoScsiAttTgtPortIndex_Object = MibTableColumn
ciscoScsiAttTgtPortIndex = _CiscoScsiAttTgtPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 6, 1, 1),
    _CiscoScsiAttTgtPortIndex_Type()
)
ciscoScsiAttTgtPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortIndex.setDescription("An administrative integer used to uniquely identify a particular currently attached target.")
_CiscoScsiAttTgtPortDscTgtIdx_Type = ScsiIndexValueOrZero
_CiscoScsiAttTgtPortDscTgtIdx_Object = MibTableColumn
ciscoScsiAttTgtPortDscTgtIdx = _CiscoScsiAttTgtPortDscTgtIdx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 6, 1, 2),
    _CiscoScsiAttTgtPortDscTgtIdx_Type()
)
ciscoScsiAttTgtPortDscTgtIdx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortDscTgtIdx.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortDscTgtIdx.setDescription("The corresponding index in the ciscoScsiIntrDiscTgtTable for this current attached target port or zero if this attached target port is not in the table.")
_CiscoScsiAttTgtPortName_Type = ScsiName
_CiscoScsiAttTgtPortName_Object = MibTableColumn
ciscoScsiAttTgtPortName = _CiscoScsiAttTgtPortName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 6, 1, 3),
    _CiscoScsiAttTgtPortName_Type()
)
ciscoScsiAttTgtPortName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortName.setDescription("The name of the remote target port attached to this initiator port.")
_CiscoScsiAttTgtPortIdentifier_Type = ScsiIdentifier
_CiscoScsiAttTgtPortIdentifier_Object = MibTableColumn
ciscoScsiAttTgtPortIdentifier = _CiscoScsiAttTgtPortIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 3, 4, 6, 1, 4),
    _CiscoScsiAttTgtPortIdentifier_Type()
)
ciscoScsiAttTgtPortIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttTgtPortIdentifier.setDescription("The identifier of the remote target port attached to this local initiator port.")
_CiscoScsiTarget_ObjectIdentity = ObjectIdentity
ciscoScsiTarget = _CiscoScsiTarget_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4)
)
_CiscoScsiTgtDevTable_Object = MibTable
ciscoScsiTgtDevTable = _CiscoScsiTgtDevTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ciscoScsiTgtDevTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtDevTable.setDescription("This table contains information about each local target device.")
_CiscoScsiTgtDevEntry_Object = MibTableRow
ciscoScsiTgtDevEntry = _CiscoScsiTgtDevEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 1, 1)
)
ciscoScsiTgtDevEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiTgtDevEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtDevEntry.setDescription("An entry (row) containing information applicable to a particular local target device. ")
_CiscoScsiTgtDevNumberOfLUs_Type = Gauge32
_CiscoScsiTgtDevNumberOfLUs_Object = MibTableColumn
ciscoScsiTgtDevNumberOfLUs = _CiscoScsiTgtDevNumberOfLUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 1, 1, 1),
    _CiscoScsiTgtDevNumberOfLUs_Type()
)
ciscoScsiTgtDevNumberOfLUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTgtDevNumberOfLUs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtDevNumberOfLUs.setDescription("This object is the number of Logical Units accessible via this local target device.")


class _CiscoScsiTgtDeviceStatus_Type(Integer32):
    """Custom type ciscoScsiTgtDeviceStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("available", 2),
          ("broken", 3),
          ("readying", 4),
          ("abnormal", 5),
          ("nonAddrFailure", 6),
          ("nonAddrFailReadying", 7),
          ("nonAddrFailAbnormal", 8))
    )


_CiscoScsiTgtDeviceStatus_Type.__name__ = "Integer32"
_CiscoScsiTgtDeviceStatus_Object = MibTableColumn
ciscoScsiTgtDeviceStatus = _CiscoScsiTgtDeviceStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 1, 1, 2),
    _CiscoScsiTgtDeviceStatus_Type()
)
ciscoScsiTgtDeviceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTgtDeviceStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtDeviceStatus.setReference("SCSI Controller Commands-2 (SCC-2) standard NCITS.318-1998 6.3.1.8 REPORT STATES service action")
if mibBuilder.loadTexts:
    ciscoScsiTgtDeviceStatus.setDescription("This object represents the status of this SCSI device, summarizing the state of both the addressable devices (i.e., the logical units) and the non-addressable devices within this SCSI device: - unknown(1): This value is used when the status cannot be determined - available(2): All addressable and non-addressable devices within the SCSI device are fully operational (i.e., no logical units have an abnormal status). - broken(3): The SCSI device is not operational and cannot be made operational without external intervention. - readying(4): One or more logical units within the SCSI device are being initialized and access to the SCSI device is temporarily limited (i.e., one or more of the logical unit have a readying status). - abnormal(5): One or more addressable devices within the SCSI device are indicating a status other than available; nevertheless, the SCSI device is operational (i.e., one or more of the logical units have an abnormal status). - nonAddrFailure(6): One or more non-addressable devices within the SCSI device have failed; nevertheless, the SCSI device is operational (i.e., no logical units have an abnormal or readying status). - nonAddrFailReadying(7): One or more non-addressable devices within the SCSI device have failed; nevertheless,one or more logical units within the SCSI device are being initialized and access to the SCSI device is temporarily limited. - nonAddrFailAbnormal(8): One or more non-addressable devices within the SCSI device have failed and one or more addressable devices within the SCSI device are indicating a status other than available however the SCSI device is operational.")
_CiscoScsiTgtDevNonAccLUs_Type = Gauge32
_CiscoScsiTgtDevNonAccLUs_Object = MibTableColumn
ciscoScsiTgtDevNonAccLUs = _CiscoScsiTgtDevNonAccLUs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 1, 1, 3),
    _CiscoScsiTgtDevNonAccLUs_Type()
)
ciscoScsiTgtDevNonAccLUs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTgtDevNonAccLUs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtDevNonAccLUs.setDescription("This object is the number of Logical Units existing but not currently accessible via this local target device.")
_CiscoScsiTgtPortTable_Object = MibTable
ciscoScsiTgtPortTable = _CiscoScsiTgtPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 2)
)
if mibBuilder.loadTexts:
    ciscoScsiTgtPortTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortTable.setDescription("This table includes all the local target ports of all the local target devices.")
_CiscoScsiTgtPortEntry_Object = MibTableRow
ciscoScsiTgtPortEntry = _CiscoScsiTgtPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 2, 1)
)
ciscoScsiTgtPortEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiPortIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiTgtPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortEntry.setDescription("An entry (row) containing information applicable to a particular local target port of a particular local target device. ")
_CiscoScsiTgtPortName_Type = ScsiName
_CiscoScsiTgtPortName_Object = MibTableColumn
ciscoScsiTgtPortName = _CiscoScsiTgtPortName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 2, 1, 1),
    _CiscoScsiTgtPortName_Type()
)
ciscoScsiTgtPortName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortName.setDescription("The name of the port assigned for use in the SCSI protocol.")
_CiscoScsiTgtPortIdentifier_Type = ScsiIdentifier
_CiscoScsiTgtPortIdentifier_Object = MibTableColumn
ciscoScsiTgtPortIdentifier = _CiscoScsiTgtPortIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 2, 1, 2),
    _CiscoScsiTgtPortIdentifier_Type()
)
ciscoScsiTgtPortIdentifier.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortIdentifier.setDescription("The identifier of the port in one of the format(s) appropriate for the type of transport.")
_CiscoScsiTgtPortInCommands_Type = Counter32
_CiscoScsiTgtPortInCommands_Object = MibTableColumn
ciscoScsiTgtPortInCommands = _CiscoScsiTgtPortInCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 2, 1, 3),
    _CiscoScsiTgtPortInCommands_Type()
)
ciscoScsiTgtPortInCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortInCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortInCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortInCommands.setDescription("This object represents the number of commands received by this target port.")
_CiscoScsiTgtPortWrMegaBytes_Type = Counter32
_CiscoScsiTgtPortWrMegaBytes_Object = MibTableColumn
ciscoScsiTgtPortWrMegaBytes = _CiscoScsiTgtPortWrMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 2, 1, 4),
    _CiscoScsiTgtPortWrMegaBytes_Type()
)
ciscoScsiTgtPortWrMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortWrMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortWrMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortWrMegaBytes.setDescription("This object represents the amount of data written in Megabytes by this target port.")
_CiscoScsiTgtPortReadMegaBytes_Type = Counter32
_CiscoScsiTgtPortReadMegaBytes_Object = MibTableColumn
ciscoScsiTgtPortReadMegaBytes = _CiscoScsiTgtPortReadMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 2, 1, 5),
    _CiscoScsiTgtPortReadMegaBytes_Type()
)
ciscoScsiTgtPortReadMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortReadMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortReadMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortReadMegaBytes.setDescription("This object represents the amount of data read in Megabytes by this target port.")
_CiscoScsiTgtPortHSInCommands_Type = Counter64
_CiscoScsiTgtPortHSInCommands_Object = MibTableColumn
ciscoScsiTgtPortHSInCommands = _CiscoScsiTgtPortHSInCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 2, 1, 6),
    _CiscoScsiTgtPortHSInCommands_Type()
)
ciscoScsiTgtPortHSInCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortHSInCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortHSInCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiTgtPortHSInCommands.setDescription("This object represents the number of commands received. This object provides support for systems that can quickly generate lots of commands because they run at high speed.")
_CiscoScsiRemoteInitiators_ObjectIdentity = ObjectIdentity
ciscoScsiRemoteInitiators = _CiscoScsiRemoteInitiators_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3)
)
_CiscoScsiAuthorizedIntrTable_Object = MibTable
ciscoScsiAuthorizedIntrTable = _CiscoScsiAuthorizedIntrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1)
)
if mibBuilder.loadTexts:
    ciscoScsiAuthorizedIntrTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthorizedIntrTable.setDescription("This table includes all the authorized initiator devices or ports that may attach a target device or port of the local SCSI entity and that may interest an administrator, like statistics.")
_CiscoScsiAuthorizedIntrEntry_Object = MibTableRow
ciscoScsiAuthorizedIntrEntry = _CiscoScsiAuthorizedIntrEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1)
)
ciscoScsiAuthorizedIntrEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiAuthIntrTgtPortIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiAuthIntrIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiAuthorizedIntrEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthorizedIntrEntry.setDescription("An entry (row) represents a remote initiator port that may attach the local target port.")
_CiscoScsiAuthIntrTgtPortIndex_Type = ScsiPortIndexValueOrZero
_CiscoScsiAuthIntrTgtPortIndex_Object = MibTableColumn
ciscoScsiAuthIntrTgtPortIndex = _CiscoScsiAuthIntrTgtPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 1),
    _CiscoScsiAuthIntrTgtPortIndex_Type()
)
ciscoScsiAuthIntrTgtPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrTgtPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrTgtPortIndex.setDescription("This object is: - the index of the local scsi target port, - or zero, if this entry refers to a local target device.")
_CiscoScsiAuthIntrIndex_Type = ScsiIndexValue
_CiscoScsiAuthIntrIndex_Object = MibTableColumn
ciscoScsiAuthIntrIndex = _CiscoScsiAuthIntrIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 2),
    _CiscoScsiAuthIntrIndex_Type()
)
ciscoScsiAuthIntrIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrIndex.setDescription("This object is an administrative integer used to uniquely identify a particular authorized initiator. (Authorized to attach to this target device or port.)")
_CiscoScsiAuthIntrDevOrPort_Type = ScsiDeviceOrPort
_CiscoScsiAuthIntrDevOrPort_Object = MibTableColumn
ciscoScsiAuthIntrDevOrPort = _CiscoScsiAuthIntrDevOrPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 3),
    _CiscoScsiAuthIntrDevOrPort_Type()
)
ciscoScsiAuthIntrDevOrPort.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrDevOrPort.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrDevOrPort.setDescription("This object specifies if this entry refers to a remote initiator port or a device.")
_CiscoScsiAuthIntrName_Type = ScsiName
_CiscoScsiAuthIntrName_Object = MibTableColumn
ciscoScsiAuthIntrName = _CiscoScsiAuthIntrName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 4),
    _CiscoScsiAuthIntrName_Type()
)
ciscoScsiAuthIntrName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrName.setDescription("The name of the remote initiator device or port authorized to attach this local target device or port.")
_CiscoScsiAuthIntrLunMapIndex_Type = ScsiIndexValueOrZero
_CiscoScsiAuthIntrLunMapIndex_Object = MibTableColumn
ciscoScsiAuthIntrLunMapIndex = _CiscoScsiAuthIntrLunMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 5),
    _CiscoScsiAuthIntrLunMapIndex_Type()
)
ciscoScsiAuthIntrLunMapIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrLunMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrLunMapIndex.setDescription("This object identifies the set of entries in the ciscoScsiLunMapTable for which ciscoScsiLunMapIndex has the same value as the value of this object. The identified set of entries constitute the LUN map to be used for accessing logical units when the remote initiator corresponding to this entry is attached to any local target corresponding to this entry. Note that this object has a value of zero if this entry should use the default LUN map.")
_CiscoScsiAuthIntrAttachedTimes_Type = Counter32
_CiscoScsiAuthIntrAttachedTimes_Object = MibTableColumn
ciscoScsiAuthIntrAttachedTimes = _CiscoScsiAuthIntrAttachedTimes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 6),
    _CiscoScsiAuthIntrAttachedTimes_Type()
)
ciscoScsiAuthIntrAttachedTimes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrAttachedTimes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrAttachedTimes.setUnits("Times")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrAttachedTimes.setDescription("This object indicates the number of times that this remote initiator has transitioned from unattached to attached to this local target device or port.")
_CiscoScsiAuthIntrOutCommands_Type = Counter32
_CiscoScsiAuthIntrOutCommands_Object = MibTableColumn
ciscoScsiAuthIntrOutCommands = _CiscoScsiAuthIntrOutCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 7),
    _CiscoScsiAuthIntrOutCommands_Type()
)
ciscoScsiAuthIntrOutCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrOutCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrOutCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrOutCommands.setDescription("This object indicates the number of commands that the remote initiator corresponding to this entry has sent to the local target device or port corresponding to this entry.")
_CiscoScsiAuthIntrReadMegaBytes_Type = Counter32
_CiscoScsiAuthIntrReadMegaBytes_Object = MibTableColumn
ciscoScsiAuthIntrReadMegaBytes = _CiscoScsiAuthIntrReadMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 8),
    _CiscoScsiAuthIntrReadMegaBytes_Type()
)
ciscoScsiAuthIntrReadMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrReadMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrReadMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrReadMegaBytes.setDescription("This object indicates the amount of data in Megabytes that the remote initiator corresponding to this entry has read from the local target device or port corresponding to this entry.")
_CiscoScsiAuthIntrWrMegaBytes_Type = Counter32
_CiscoScsiAuthIntrWrMegaBytes_Object = MibTableColumn
ciscoScsiAuthIntrWrMegaBytes = _CiscoScsiAuthIntrWrMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 9),
    _CiscoScsiAuthIntrWrMegaBytes_Type()
)
ciscoScsiAuthIntrWrMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrWrMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrWrMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrWrMegaBytes.setDescription("This object indicates the amount of data in Megabytes that the remote initiator corresponding to this entry has written from the local target device or port corresponding to this entry.")
_CiscoScsiAuthIntrHSOutCommands_Type = Counter64
_CiscoScsiAuthIntrHSOutCommands_Object = MibTableColumn
ciscoScsiAuthIntrHSOutCommands = _CiscoScsiAuthIntrHSOutCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 10),
    _CiscoScsiAuthIntrHSOutCommands_Type()
)
ciscoScsiAuthIntrHSOutCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrHSOutCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrHSOutCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrHSOutCommands.setDescription("This object represents the number of commands sent by the remote initiator corresponding to this entry to the local target device or port corresponding to this entry. This object provides support for systems which can quickly generate lots of commands because they run at high speed.")
_CiscoScsiAuthIntrLastCreation_Type = TimeStamp
_CiscoScsiAuthIntrLastCreation_Object = MibTableColumn
ciscoScsiAuthIntrLastCreation = _CiscoScsiAuthIntrLastCreation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 11),
    _CiscoScsiAuthIntrLastCreation_Type()
)
ciscoScsiAuthIntrLastCreation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrLastCreation.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrLastCreation.setDescription("This object indicates the value of sysUpTime when this row was last created.")
_CiscoScsiAuthIntrRowStatus_Type = RowStatus
_CiscoScsiAuthIntrRowStatus_Object = MibTableColumn
ciscoScsiAuthIntrRowStatus = _CiscoScsiAuthIntrRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 1, 1, 12),
    _CiscoScsiAuthIntrRowStatus_Type()
)
ciscoScsiAuthIntrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAuthIntrRowStatus.setDescription("This object allows an administrator to create or delete this entry.")
_CiscoScsiAttIntrPrtTable_Object = MibTable
ciscoScsiAttIntrPrtTable = _CiscoScsiAttIntrPrtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 2)
)
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtTable.setDescription("This table includes all the remote initiator ports that are currently attached to each local target port of this local entity.")
_CiscoScsiAttIntrPrtEntry_Object = MibTableRow
ciscoScsiAttIntrPrtEntry = _CiscoScsiAttIntrPrtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 2, 1)
)
ciscoScsiAttIntrPrtEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiPortIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiAttIntrPrtIdx"),
)
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtEntry.setDescription("An entry (row) represents a remote initiator currently attached to a particular local target port of a particular target device of a particular SCSI entity.")
_CiscoScsiAttIntrPrtIdx_Type = ScsiIndexValue
_CiscoScsiAttIntrPrtIdx_Object = MibTableColumn
ciscoScsiAttIntrPrtIdx = _CiscoScsiAttIntrPrtIdx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 2, 1, 1),
    _CiscoScsiAttIntrPrtIdx_Type()
)
ciscoScsiAttIntrPrtIdx.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtIdx.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtIdx.setDescription("An administrative integer used to uniquely identify a particular attached remote initiator port.")
_CiscoScsiAttIntrPrtAuthIntrIdx_Type = ScsiIndexValueOrZero
_CiscoScsiAttIntrPrtAuthIntrIdx_Object = MibTableColumn
ciscoScsiAttIntrPrtAuthIntrIdx = _CiscoScsiAttIntrPrtAuthIntrIdx_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 2, 1, 2),
    _CiscoScsiAttIntrPrtAuthIntrIdx_Type()
)
ciscoScsiAttIntrPrtAuthIntrIdx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtAuthIntrIdx.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtAuthIntrIdx.setDescription("This object is the corresponding index in the ciscoScsiAuthorizedIntrTable for this current attached remote initiator or zero if this remote attached initiator is not configured in that table.")
_CiscoScsiAttIntrPrtName_Type = ScsiName
_CiscoScsiAttIntrPrtName_Object = MibTableColumn
ciscoScsiAttIntrPrtName = _CiscoScsiAttIntrPrtName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 2, 1, 3),
    _CiscoScsiAttIntrPrtName_Type()
)
ciscoScsiAttIntrPrtName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtName.setDescription("The name of the remote initiator attached to this local target port.")
_CiscoScsiAttIntrPrtId_Type = ScsiIdentifier
_CiscoScsiAttIntrPrtId_Object = MibTableColumn
ciscoScsiAttIntrPrtId = _CiscoScsiAttIntrPrtId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 4, 3, 2, 1, 4),
    _CiscoScsiAttIntrPrtId_Type()
)
ciscoScsiAttIntrPrtId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiAttIntrPrtId.setDescription("The identifier of the remote initiator attached to this local target port.")
_CiscoScsiLogicalUnit_ObjectIdentity = ObjectIdentity
ciscoScsiLogicalUnit = _CiscoScsiLogicalUnit_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5)
)
_CiscoScsiLuTable_Object = MibTable
ciscoScsiLuTable = _CiscoScsiLuTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ciscoScsiLuTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuTable.setDescription("This table includes all the logical units exposed by a local target device.")
_CiscoScsiLuEntry_Object = MibTableRow
ciscoScsiLuEntry = _CiscoScsiLuEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1)
)
ciscoScsiLuEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiLuIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiLuEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuEntry.setDescription("An entry (row) contains information applicable to a particular logical unit of a particular local target device. ")
_CiscoScsiLuIndex_Type = ScsiIndexValue
_CiscoScsiLuIndex_Object = MibTableColumn
ciscoScsiLuIndex = _CiscoScsiLuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 1),
    _CiscoScsiLuIndex_Type()
)
ciscoScsiLuIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiLuIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuIndex.setDescription("An administrative integer used to uniquely identify a particular logical unit.")
_CiscoScsiLuDefaultLun_Type = ScsiLUNOrZero
_CiscoScsiLuDefaultLun_Object = MibTableColumn
ciscoScsiLuDefaultLun = _CiscoScsiLuDefaultLun_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 2),
    _CiscoScsiLuDefaultLun_Type()
)
ciscoScsiLuDefaultLun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuDefaultLun.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuDefaultLun.setDescription("The default Logical Unit Number (LUN) for this logical unit; it is the LUN that will appear to an initiator that was not configured to see another LUN. Note that this object will have a zero-length string if this Logical Unit does not have a default LUN.")
_CiscoScsiLuWwnName_Type = ScsiNameIdOrZero
_CiscoScsiLuWwnName_Object = MibTableColumn
ciscoScsiLuWwnName = _CiscoScsiLuWwnName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 3),
    _CiscoScsiLuWwnName_Type()
)
ciscoScsiLuWwnName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuWwnName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuWwnName.setDescription("The World-Wide Name of this LU.")


class _CiscoScsiLuVendorId_Type(SnmpAdminString):
    """Custom type ciscoScsiLuVendorId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_CiscoScsiLuVendorId_Type.__name__ = "SnmpAdminString"
_CiscoScsiLuVendorId_Object = MibTableColumn
ciscoScsiLuVendorId = _CiscoScsiLuVendorId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 4),
    _CiscoScsiLuVendorId_Type()
)
ciscoScsiLuVendorId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuVendorId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuVendorId.setDescription("A string identifying the vendor of this LU according to the value in SCSI device page.")


class _CiscoScsiLuProductId_Type(SnmpAdminString):
    """Custom type ciscoScsiLuProductId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_CiscoScsiLuProductId_Type.__name__ = "SnmpAdminString"
_CiscoScsiLuProductId_Object = MibTableColumn
ciscoScsiLuProductId = _CiscoScsiLuProductId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 5),
    _CiscoScsiLuProductId_Type()
)
ciscoScsiLuProductId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuProductId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuProductId.setDescription("A string identifying the product for this LU according to the value in SCSI device page.")


class _CiscoScsiLuRevisionId_Type(SnmpAdminString):
    """Custom type ciscoScsiLuRevisionId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 79),
    )


_CiscoScsiLuRevisionId_Type.__name__ = "SnmpAdminString"
_CiscoScsiLuRevisionId_Object = MibTableColumn
ciscoScsiLuRevisionId = _CiscoScsiLuRevisionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 6),
    _CiscoScsiLuRevisionId_Type()
)
ciscoScsiLuRevisionId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuRevisionId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuRevisionId.setDescription("A string defining the product revision of this LU according to the value in SCSI device page.")
_CiscoScsiLuPeripheralType_Type = Unsigned32
_CiscoScsiLuPeripheralType_Object = MibTableColumn
ciscoScsiLuPeripheralType = _CiscoScsiLuPeripheralType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 7),
    _CiscoScsiLuPeripheralType_Type()
)
ciscoScsiLuPeripheralType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuPeripheralType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuPeripheralType.setReference(" ANSI - SCSI Primary Commands - 2 (SPC-2), T10 Project 1236- D, Revision 20, 18 July 2001 [16]")
if mibBuilder.loadTexts:
    ciscoScsiLuPeripheralType.setDescription("This object is the value returned to SCSI query VPD page 83. It can be: direct-access device, sequential-access device, printer, communication device and so on. The values that can be returned here are defined in SCSI Primary Commands -2 .")


class _CiscoScsiLuStatus_Type(Integer32):
    """Custom type ciscoScsiLuStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("available", 2),
          ("notAvailable", 3),
          ("broken", 4),
          ("readying", 5),
          ("abnormal", 6))
    )


_CiscoScsiLuStatus_Type.__name__ = "Integer32"
_CiscoScsiLuStatus_Object = MibTableColumn
ciscoScsiLuStatus = _CiscoScsiLuStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 8),
    _CiscoScsiLuStatus_Type()
)
ciscoScsiLuStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuStatus.setReference(" SCSI Controller Commands-2 (SCC-2) standard NCITS.318-1998 6.3.1.8 REPORT STATES service action")
if mibBuilder.loadTexts:
    ciscoScsiLuStatus.setDescription("The status of this logical unit: - unknown(1): The status of this logical unit cannot be determined. - available(2): The logical unit is fully operational (i.e., accepts media access SCSI commands and has no state information to report). - notAvailable(3): The logical unit is capable of being supported but not available (i.e., no logical unit is currently present or the logical unit is present but not configured for use). - broken(4): The logical unit has failed and cannot respond to SCSI commands. - readying(5): The logical unit is being initialized and access is temporarily limited. - abnormal(6): The logical unit has state information available that indicates it is operating with limits. The ciscoScsiLuState indicates what those limits are.")


class _CiscoScsiLuState_Type(Bits):
    """Custom type ciscoScsiLuState based on Bits"""
    namedValues = NamedValues(
        *(("dataLost", 0),
          ("dynamicReconfigurationInProgress", 1),
          ("exposed", 2),
          ("fractionallyExposed", 3),
          ("partiallyExposed", 4),
          ("protectedRebuild", 5),
          ("protectionDisabled", 6),
          ("rebuild", 7),
          ("recalculate", 8),
          ("spareInUse", 9),
          ("verifyInProgress", 10))
    )

_CiscoScsiLuState_Type.__name__ = "Bits"
_CiscoScsiLuState_Object = MibTableColumn
ciscoScsiLuState = _CiscoScsiLuState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 9),
    _CiscoScsiLuState_Type()
)
ciscoScsiLuState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuState.setReference(" SCSI Controller Commands-2 (SCC-2) standard NCITS.318-1998 6.3.1.8 REPORT STATES service action")
if mibBuilder.loadTexts:
    ciscoScsiLuState.setDescription("According the bit position: 0 Data lost: Within the logical unit data has been lost. 1 Dynamic reconfiguration in progress: The logical unit is being reconfigured. In this state all data is still protected. 2 Exposed: Within the logical unit data is not protected. In this state all data is still valid, however, loss of data/data-availability is unavoidable in the event of a failure. 3 Fractionally exposed: Within the logical unit part of the data is not protected. In this state all data is still valid, however, a failure may cause a loss of data or a loss of data availability. 4 Partially exposed: Within the logical unit one or more underlying storage devices have failed. In this state all data is still protected. 5 Protected rebuild: The logical unit is in the process of a rebuild operation. In this state all data is protected. 6 Protection disabled: Within the logical unit the data protection method has been disabled. In this state all data is still valid, however, however, loss of data/data-availability is unavoidable in the event of a failure. 7 Rebuild: The data protection method is in the process of rebuilding data. In this state data is not protected. 8 Recalculate: The logical unit is in the process of a recalculate operation. 9 Spare in use: Within the logical unit a storage device in full or part being used to store data. In this state all data is still protected. 10 Verify in progress: Within the logical unit data is being verified.")
_CiscoScsiLuInCommands_Type = Counter32
_CiscoScsiLuInCommands_Object = MibTableColumn
ciscoScsiLuInCommands = _CiscoScsiLuInCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 10),
    _CiscoScsiLuInCommands_Type()
)
ciscoScsiLuInCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuInCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuInCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiLuInCommands.setDescription(" This object represents the number of commands received by this logical unit.")
_CiscoScsiLuReadMegaBytes_Type = Counter32
_CiscoScsiLuReadMegaBytes_Object = MibTableColumn
ciscoScsiLuReadMegaBytes = _CiscoScsiLuReadMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 11),
    _CiscoScsiLuReadMegaBytes_Type()
)
ciscoScsiLuReadMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuReadMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuReadMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiLuReadMegaBytes.setDescription(" This object represents the amount of data in Megabytes read from this logical unit.")
_CiscoScsiLuWrittenMegaBytes_Type = Counter32
_CiscoScsiLuWrittenMegaBytes_Object = MibTableColumn
ciscoScsiLuWrittenMegaBytes = _CiscoScsiLuWrittenMegaBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 12),
    _CiscoScsiLuWrittenMegaBytes_Type()
)
ciscoScsiLuWrittenMegaBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuWrittenMegaBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuWrittenMegaBytes.setUnits("Megabytes")
if mibBuilder.loadTexts:
    ciscoScsiLuWrittenMegaBytes.setDescription(" This object represents the amount of data in Megabytes written by this logical unit.")
_CiscoScsiLuInResets_Type = Counter32
_CiscoScsiLuInResets_Object = MibTableColumn
ciscoScsiLuInResets = _CiscoScsiLuInResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 13),
    _CiscoScsiLuInResets_Type()
)
ciscoScsiLuInResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuInResets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuInResets.setUnits("resets")
if mibBuilder.loadTexts:
    ciscoScsiLuInResets.setDescription(" This object represents the number of resets received by this logical unit.")
_CiscoScsiLuOutQueueFullStatus_Type = Counter32
_CiscoScsiLuOutQueueFullStatus_Object = MibTableColumn
ciscoScsiLuOutQueueFullStatus = _CiscoScsiLuOutQueueFullStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 14),
    _CiscoScsiLuOutQueueFullStatus_Type()
)
ciscoScsiLuOutQueueFullStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuOutQueueFullStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuOutQueueFullStatus.setDescription(" This object represents the number of queue full statuses received by this logical unit.")
_CiscoScsiLuHSInCommands_Type = Counter64
_CiscoScsiLuHSInCommands_Object = MibTableColumn
ciscoScsiLuHSInCommands = _CiscoScsiLuHSInCommands_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 1, 1, 15),
    _CiscoScsiLuHSInCommands_Type()
)
ciscoScsiLuHSInCommands.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuHSInCommands.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuHSInCommands.setUnits("commands")
if mibBuilder.loadTexts:
    ciscoScsiLuHSInCommands.setDescription(" This object represents the number of commands received by this logical unit. This object provides support for systems that can quickly generate lots of commands because they run at high speed.")
_CiscoScsiLuIdTable_Object = MibTable
ciscoScsiLuIdTable = _CiscoScsiLuIdTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 2)
)
if mibBuilder.loadTexts:
    ciscoScsiLuIdTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuIdTable.setDescription("A table of identifiers for all logical units exposed by local targets device.")
_CiscoScsiLuIdEntry_Object = MibTableRow
ciscoScsiLuIdEntry = _CiscoScsiLuIdEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 2, 1)
)
ciscoScsiLuIdEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiLuIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiLuIdIndex"),
)
if mibBuilder.loadTexts:
    ciscoScsiLuIdEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuIdEntry.setDescription("An entry (row) containing information applicable to a particular identifier for a particular logical unit. ")
_CiscoScsiLuIdIndex_Type = ScsiIndexValue
_CiscoScsiLuIdIndex_Object = MibTableColumn
ciscoScsiLuIdIndex = _CiscoScsiLuIdIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 2, 1, 1),
    _CiscoScsiLuIdIndex_Type()
)
ciscoScsiLuIdIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiLuIdIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuIdIndex.setDescription(" This object represents an arbitrary integer used to uniquely identify a particular LU Identifier within a particular logical unit within a particular SCSI target device within a particular SCSI instance.")
_CiscoScsiLuIdCodeSet_Type = ScsiIdCodeSet
_CiscoScsiLuIdCodeSet_Object = MibTableColumn
ciscoScsiLuIdCodeSet = _CiscoScsiLuIdCodeSet_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 2, 1, 2),
    _CiscoScsiLuIdCodeSet_Type()
)
ciscoScsiLuIdCodeSet.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuIdCodeSet.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuIdCodeSet.setReference(" ANSI - SCSI Primary Commands - 2 ((SPC-2), Revision 20, Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]")
if mibBuilder.loadTexts:
    ciscoScsiLuIdCodeSet.setDescription("This object specifies the code set in use with this identifier. The value is represented in the same format as is contained in the identifier's Identification Descriptor within the Logical Unit's Device Identification Page.")
_CiscoScsiLuIdAssociation_Type = ScsiIdAssociation
_CiscoScsiLuIdAssociation_Object = MibTableColumn
ciscoScsiLuIdAssociation = _CiscoScsiLuIdAssociation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 2, 1, 3),
    _CiscoScsiLuIdAssociation_Type()
)
ciscoScsiLuIdAssociation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuIdAssociation.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuIdAssociation.setReference(" ANSI - SCSI Primary Commands - 2 (SPC-2), Revision 20, Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]")
if mibBuilder.loadTexts:
    ciscoScsiLuIdAssociation.setDescription("This object specifies what the identifier is associated with (e.g, with the addressed physical/logical device or with a particular port). The value is represented in the same format as is contained in the identifier's Identification Descriptor within the Logical Unit's Device Identification Page.")
_CiscoScsiLuIdType_Type = ScsiIdType
_CiscoScsiLuIdType_Object = MibTableColumn
ciscoScsiLuIdType = _CiscoScsiLuIdType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 2, 1, 4),
    _CiscoScsiLuIdType_Type()
)
ciscoScsiLuIdType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuIdType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuIdType.setReference(" ANSI - SCSI Primary Commands - 2 (SPC-2), Revision 20, Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]")
if mibBuilder.loadTexts:
    ciscoScsiLuIdType.setDescription("This object specifies the type of the identifier. The value is represented in the same format as is contained in the identifier's Identification Descriptor within the Logical Unit's Device Identification Page.")
_CiscoScsiLuIdValue_Type = ScsiIdValue
_CiscoScsiLuIdValue_Object = MibTableColumn
ciscoScsiLuIdValue = _CiscoScsiLuIdValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 2, 1, 5),
    _CiscoScsiLuIdValue_Type()
)
ciscoScsiLuIdValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoScsiLuIdValue.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLuIdValue.setReference(" ANSI - SCSI Primary Commands - 2 (SPC-2), Chapter 8: section 8.4.4, page 210 Vital Product Data Parameters [16]")
if mibBuilder.loadTexts:
    ciscoScsiLuIdValue.setDescription(" This object represents the actual value of this identifier. The format is defined by the objects ciscoScsiLuIdCodeSet, ciscoScsiLuIdAssociation, ciscoScsiLuIdType. The value is represented in the same format as is contained in the identifier's Identification Descriptor within the Logical Unit's Device Identification Page.")
_CiscoScsiLunMapTable_Object = MibTable
ciscoScsiLunMapTable = _CiscoScsiLunMapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 3)
)
if mibBuilder.loadTexts:
    ciscoScsiLunMapTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLunMapTable.setDescription("This table includes LUNs additional to the default one. A logical unit may have a different Logical Unit Number for different initiators. This table provides a mapping between a logical unit and a logical unit number.")
_CiscoScsiLunMapEntry_Object = MibTableRow
ciscoScsiLunMapEntry = _CiscoScsiLunMapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 3, 1)
)
ciscoScsiLunMapEntry.setIndexNames(
    (0, "CISCO-SCSI-MIB", "ciscoScsiInstIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiDeviceIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiLunMapIndex"),
    (0, "CISCO-SCSI-MIB", "ciscoScsiLunMapLun"),
)
if mibBuilder.loadTexts:
    ciscoScsiLunMapEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLunMapEntry.setDescription("An entry containing information about the mapping of a particular Logical Unit to a particular LUN. The set of entries which all have the same values of ciscoScsiInstIndex, ciscoScsiDeviceIndex and ciscoScsiLunMapIndex constitute a LUN Map.")
_CiscoScsiLunMapIndex_Type = ScsiIndexValue
_CiscoScsiLunMapIndex_Object = MibTableColumn
ciscoScsiLunMapIndex = _CiscoScsiLunMapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 3, 1, 1),
    _CiscoScsiLunMapIndex_Type()
)
ciscoScsiLunMapIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiLunMapIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLunMapIndex.setDescription("An administrative integer used to uniquely identify a particular LunMap.")
_CiscoScsiLunMapLun_Type = ScsiLUNOrZero
_CiscoScsiLunMapLun_Object = MibTableColumn
ciscoScsiLunMapLun = _CiscoScsiLunMapLun_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 3, 1, 2),
    _CiscoScsiLunMapLun_Type()
)
ciscoScsiLunMapLun.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoScsiLunMapLun.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLunMapLun.setDescription("This object specifies the Logical Unit Number, to which a logical unit is mapped by this row.")
_CiscoScsiLunMapLuIndex_Type = ScsiIndexValue
_CiscoScsiLunMapLuIndex_Object = MibTableColumn
ciscoScsiLunMapLuIndex = _CiscoScsiLunMapLuIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 3, 1, 3),
    _CiscoScsiLunMapLuIndex_Type()
)
ciscoScsiLunMapLuIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiLunMapLuIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLunMapLuIndex.setDescription("This object identifies the logical unit for which the value of ciscoScsiLuIndex is the same as the value of this object. The identified logical unit is the one mapped to a LUN by this row.")
_CiscoScsiLunMapRowStatus_Type = RowStatus
_CiscoScsiLunMapRowStatus_Object = MibTableColumn
ciscoScsiLunMapRowStatus = _CiscoScsiLunMapRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 1, 5, 3, 1, 4),
    _CiscoScsiLunMapRowStatus_Type()
)
ciscoScsiLunMapRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoScsiLunMapRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLunMapRowStatus.setDescription("This object allows an administrator to create and delete this entry.")
_CiscoScsiNotification_ObjectIdentity = ObjectIdentity
ciscoScsiNotification = _CiscoScsiNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 2)
)
_CiscoScsiNotifications_ObjectIdentity = ObjectIdentity
ciscoScsiNotifications = _CiscoScsiNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 2, 0)
)
_CiscoScsiConformance_ObjectIdentity = ObjectIdentity
ciscoScsiConformance = _CiscoScsiConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3)
)
_CiscoScsiCompliances_ObjectIdentity = ObjectIdentity
ciscoScsiCompliances = _CiscoScsiCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 1)
)
_CiscoScsiGroups_ObjectIdentity = ObjectIdentity
ciscoScsiGroups = _CiscoScsiGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2)
)

# Managed Objects groups

ciscoScsiDeviceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 1)
)
ciscoScsiDeviceGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiInstAlias"),
        ("CISCO-SCSI-MIB", "ciscoScsiInstSoftwareIndex"),
        ("CISCO-SCSI-MIB", "ciscoScsiInstVendorVersion"),
        ("CISCO-SCSI-MIB", "ciscoScsiInstNotifEnable"),
        ("CISCO-SCSI-MIB", "ciscoScsiDeviceAlias"),
        ("CISCO-SCSI-MIB", "ciscoScsiDeviceRole"),
        ("CISCO-SCSI-MIB", "ciscoScsiDevicePortNumber"),
        ("CISCO-SCSI-MIB", "ciscoScsiPortRole"),
        ("CISCO-SCSI-MIB", "ciscoScsiPortTrnsptPtr"),
        ("CISCO-SCSI-MIB", "ciscoScsiTrnsptType"),
        ("CISCO-SCSI-MIB", "ciscoScsiTrnsptPointer"),
        ("CISCO-SCSI-MIB", "ciscoScsiTrnsptDevName"))
)
if mibBuilder.loadTexts:
    ciscoScsiDeviceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDeviceGroup.setDescription("A collection of objects providing information about SCSI instances, devices and ports.")

ciscoScsiInitiatorGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 2)
)
ciscoScsiInitiatorGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiIntrDevAccMode"),
        ("CISCO-SCSI-MIB", "ciscoScsiIntrPrtName"),
        ("CISCO-SCSI-MIB", "ciscoScsiIntrPrtIdentifier"),
        ("CISCO-SCSI-MIB", "ciscoScsiAttTgtPortDscTgtIdx"),
        ("CISCO-SCSI-MIB", "ciscoScsiAttTgtPortName"),
        ("CISCO-SCSI-MIB", "ciscoScsiAttTgtPortIdentifier"))
)
if mibBuilder.loadTexts:
    ciscoScsiInitiatorGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInitiatorGroup.setDescription("This group is relevant for an initiator device and port.")

ciscoScsiDiscoveryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 3)
)
ciscoScsiDiscoveryGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiDscTgtDevOrPort"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscTgtName"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscTgtConfigured"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscTgtDiscovered"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscTgtRowStatus"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscTgtLastCreation"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscLunLun"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscLunIdCodeSet"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscLunIdAssociation"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscLunIdType"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscLunIdValue"))
)
if mibBuilder.loadTexts:
    ciscoScsiDiscoveryGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDiscoveryGroup.setDescription("This group is relevant for the discovered targets by an initiator port.")

ciscoScsiTargetGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 4)
)
ciscoScsiTargetGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiTgtDevNumberOfLUs"),
        ("CISCO-SCSI-MIB", "ciscoScsiTgtDeviceStatus"),
        ("CISCO-SCSI-MIB", "ciscoScsiTgtDevNonAccLUs"),
        ("CISCO-SCSI-MIB", "ciscoScsiTgtPortName"),
        ("CISCO-SCSI-MIB", "ciscoScsiTgtPortIdentifier"),
        ("CISCO-SCSI-MIB", "ciscoScsiAttIntrPrtAuthIntrIdx"),
        ("CISCO-SCSI-MIB", "ciscoScsiAttIntrPrtName"),
        ("CISCO-SCSI-MIB", "ciscoScsiAttIntrPrtId"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuDefaultLun"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuWwnName"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuVendorId"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuProductId"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuRevisionId"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuPeripheralType"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuStatus"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuState"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuIdCodeSet"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuIdAssociation"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuIdType"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuIdValue"))
)
if mibBuilder.loadTexts:
    ciscoScsiTargetGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTargetGroup.setDescription("This group is relevant for a target device and port.")

ciscoScsiLunMapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 5)
)
ciscoScsiLunMapGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiLunMapLuIndex"),
        ("CISCO-SCSI-MIB", "ciscoScsiLunMapRowStatus"),
        ("CISCO-SCSI-MIB", "ciscoScsiAuthIntrDevOrPort"),
        ("CISCO-SCSI-MIB", "ciscoScsiAuthIntrName"),
        ("CISCO-SCSI-MIB", "ciscoScsiAuthIntrLunMapIndex"),
        ("CISCO-SCSI-MIB", "ciscoScsiAuthIntrLastCreation"),
        ("CISCO-SCSI-MIB", "ciscoScsiAuthIntrRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoScsiLunMapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLunMapGroup.setDescription("This group is a collection of attributes regarding the mapping between logical unit number, logical unit and target device.")

ciscoScsiTargetStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 6)
)
ciscoScsiTargetStatsGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiTgtPortInCommands"),
        ("CISCO-SCSI-MIB", "ciscoScsiTgtPortWrMegaBytes"),
        ("CISCO-SCSI-MIB", "ciscoScsiTgtPortReadMegaBytes"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuInCommands"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuReadMegaBytes"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuWrittenMegaBytes"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuInResets"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuOutQueueFullStatus"))
)
if mibBuilder.loadTexts:
    ciscoScsiTargetStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTargetStatsGroup.setDescription("This group is a collection of statistics for all implementations of the SCSI MIB that contain targets.")

ciscoScsiTargetHSStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 7)
)
ciscoScsiTargetHSStatsGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiTgtPortHSInCommands"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuHSInCommands"))
)
if mibBuilder.loadTexts:
    ciscoScsiTargetHSStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiTargetHSStatsGroup.setDescription("This group is a collection of high speed statistics for all implementations of the SCSI MIB that contain targets.")

ciscoScsiLunMapStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 8)
)
ciscoScsiLunMapStatsGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiAuthIntrAttachedTimes"),
        ("CISCO-SCSI-MIB", "ciscoScsiAuthIntrOutCommands"),
        ("CISCO-SCSI-MIB", "ciscoScsiAuthIntrReadMegaBytes"),
        ("CISCO-SCSI-MIB", "ciscoScsiAuthIntrWrMegaBytes"))
)
if mibBuilder.loadTexts:
    ciscoScsiLunMapStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLunMapStatsGroup.setDescription("This group is a collection of statistics regarding initiators authorized to attach local logical unit and target device.")

ciscoScsiLunMapHSStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 9)
)
ciscoScsiLunMapHSStatsGroup.setObjects(
    ("CISCO-SCSI-MIB", "ciscoScsiAuthIntrHSOutCommands")
)
if mibBuilder.loadTexts:
    ciscoScsiLunMapHSStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiLunMapHSStatsGroup.setDescription("This group is a collection of high speed statistics regarding initiators authorized to attach local logical unit and target device.")

ciscoScsiInitiatorStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 10)
)
ciscoScsiInitiatorStatsGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiIntrDevOutResets"),
        ("CISCO-SCSI-MIB", "ciscoScsiIntrPrtOutCommands"),
        ("CISCO-SCSI-MIB", "ciscoScsiIntrPrtWrMegaBytes"),
        ("CISCO-SCSI-MIB", "ciscoScsiIntrPrtReadMegaBytes"))
)
if mibBuilder.loadTexts:
    ciscoScsiInitiatorStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInitiatorStatsGroup.setDescription("This group is a collection of statistics for all implementations of the SCSI MIB that contain initiators.")

ciscoScsiInitiatorHSStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 11)
)
ciscoScsiInitiatorHSStatsGroup.setObjects(
    ("CISCO-SCSI-MIB", "ciscoScsiIntrPrtHSOutCommands")
)
if mibBuilder.loadTexts:
    ciscoScsiInitiatorHSStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiInitiatorHSStatsGroup.setDescription("This group is a collection of high speed statistics for all implementations of the SCSI MIB that contain initiators.")

ciscoScsiDiscoveryStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 12)
)
ciscoScsiDiscoveryStatsGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiDscTgtInCommands"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscTgtReadMegaBytes"),
        ("CISCO-SCSI-MIB", "ciscoScsiDscTgtWrMegaBytes"))
)
if mibBuilder.loadTexts:
    ciscoScsiDiscoveryStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDiscoveryStatsGroup.setDescription("This group is a collection of statistics for all implementations of the SCSI MIB that contain discovered initiators.")

ciscoScsiDiscoveryHSStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 13)
)
ciscoScsiDiscoveryHSStatsGroup.setObjects(
    ("CISCO-SCSI-MIB", "ciscoScsiDscTgtHSInCommands")
)
if mibBuilder.loadTexts:
    ciscoScsiDiscoveryHSStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDiscoveryHSStatsGroup.setDescription("This group is a collection of high speed statistics for all implementations of the SCSI MIB that contain discovered initiators.")

ciscoScsiDeviceStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 14)
)
ciscoScsiDeviceStatGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiDeviceResets"),
        ("CISCO-SCSI-MIB", "ciscoScsiPortBusyStatuses"))
)
if mibBuilder.loadTexts:
    ciscoScsiDeviceStatGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoScsiDeviceStatGroup.setDescription("A collection of statistics regarding about SCSI devices and ports.")


# Notification objects

ciscoScsiTgtDevStatusChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 2, 0, 1)
)
ciscoScsiTgtDevStatusChanged.setObjects(
    ("CISCO-SCSI-MIB", "ciscoScsiTgtDeviceStatus")
)
if mibBuilder.loadTexts:
    ciscoScsiTgtDevStatusChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoScsiTgtDevStatusChanged.setDescription(" A notification will be generated for each occurrence of the abnormal status (e.g., if the SCSI target device's current status is abnormal) providing that the SCSI instance's value of ciscoScsiInstNotifEnable is enabled. An SNMP agent implementing the SCSI MIB should not send more than three SCSI identical notifications in any 10-second period.")

ciscoScsiLuStatusChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 2, 0, 2)
)
ciscoScsiLuStatusChanged.setObjects(
    ("CISCO-SCSI-MIB", "ciscoScsiLuStatus")
)
if mibBuilder.loadTexts:
    ciscoScsiLuStatusChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoScsiLuStatusChanged.setDescription(" A notification will be generated each time that ciscoScsiLuStatus will change providing that the SCSI instance's value of ciscoScsiInstScsiNotificationsEnable is enabled. An SNMP agent implementing the SCSI MIB should not send more than three SCSI identical notifications in any 10-second period.")


# Notifications groups

ciscoScsiNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 2, 15)
)
ciscoScsiNotifGroup.setObjects(
      *(("CISCO-SCSI-MIB", "ciscoScsiTgtDevStatusChanged"),
        ("CISCO-SCSI-MIB", "ciscoScsiLuStatusChanged"))
)
if mibBuilder.loadTexts:
    ciscoScsiNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoScsiNotifGroup.setDescription("This group is a collection of notifications.")


# Agent capabilities


# Module compliance

ciscoScsiCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 95, 3, 1, 1)
)
ciscoScsiCompliance.setObjects(
    ("CISCO-SCSI-MIB", "ciscoScsiDeviceGroup")
)
if mibBuilder.loadTexts:
    ciscoScsiCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoScsiCompliance.setDescription("Describes the requirements for compliance to this SCSI MIB. If an implementation can be both a target and an initiator, all groups are mandatory.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SCSI-MIB",
    **{"ScsiLUNOrZero": ScsiLUNOrZero,
       "ScsiIndexValue": ScsiIndexValue,
       "ScsiPortIndexValueOrZero": ScsiPortIndexValueOrZero,
       "ScsiIndexValueOrZero": ScsiIndexValueOrZero,
       "ScsiIdentifier": ScsiIdentifier,
       "ScsiName": ScsiName,
       "ScsiNameIdOrZero": ScsiNameIdOrZero,
       "ScsiDeviceOrPort": ScsiDeviceOrPort,
       "ScsiIdCodeSet": ScsiIdCodeSet,
       "ScsiIdAssociation": ScsiIdAssociation,
       "ScsiIdType": ScsiIdType,
       "ScsiIdValue": ScsiIdValue,
       "HrSWInstalledIndexOrZero": HrSWInstalledIndexOrZero,
       "ciscoScsiMIB": ciscoScsiMIB,
       "ciscoScsiObjects": ciscoScsiObjects,
       "ciscoScsiTransportTypes": ciscoScsiTransportTypes,
       "ciscoScsiTranportOther": ciscoScsiTranportOther,
       "ciscoScsiTranportSPI": ciscoScsiTranportSPI,
       "ciscoScsiTransportFCP": ciscoScsiTransportFCP,
       "ciscoScsiTransportSRP": ciscoScsiTransportSRP,
       "ciscoScsiTransportISCSI": ciscoScsiTransportISCSI,
       "ciscoScsiTransportSBP": ciscoScsiTransportSBP,
       "ciscoScsiGeneral": ciscoScsiGeneral,
       "ciscoScsiInstanceTable": ciscoScsiInstanceTable,
       "ciscoScsiInstanceEntry": ciscoScsiInstanceEntry,
       "ciscoScsiInstIndex": ciscoScsiInstIndex,
       "ciscoScsiInstAlias": ciscoScsiInstAlias,
       "ciscoScsiInstSoftwareIndex": ciscoScsiInstSoftwareIndex,
       "ciscoScsiInstVendorVersion": ciscoScsiInstVendorVersion,
       "ciscoScsiInstNotifEnable": ciscoScsiInstNotifEnable,
       "ciscoScsiDeviceTable": ciscoScsiDeviceTable,
       "ciscoScsiDeviceEntry": ciscoScsiDeviceEntry,
       "ciscoScsiDeviceIndex": ciscoScsiDeviceIndex,
       "ciscoScsiDeviceAlias": ciscoScsiDeviceAlias,
       "ciscoScsiDeviceRole": ciscoScsiDeviceRole,
       "ciscoScsiDevicePortNumber": ciscoScsiDevicePortNumber,
       "ciscoScsiDeviceResets": ciscoScsiDeviceResets,
       "ciscoScsiPortTable": ciscoScsiPortTable,
       "ciscoScsiPortEntry": ciscoScsiPortEntry,
       "ciscoScsiPortIndex": ciscoScsiPortIndex,
       "ciscoScsiPortRole": ciscoScsiPortRole,
       "ciscoScsiPortTrnsptPtr": ciscoScsiPortTrnsptPtr,
       "ciscoScsiPortBusyStatuses": ciscoScsiPortBusyStatuses,
       "ciscoScsiTrnsptTable": ciscoScsiTrnsptTable,
       "ciscoScsiTrnsptEntry": ciscoScsiTrnsptEntry,
       "ciscoScsiTrnsptIndex": ciscoScsiTrnsptIndex,
       "ciscoScsiTrnsptType": ciscoScsiTrnsptType,
       "ciscoScsiTrnsptPointer": ciscoScsiTrnsptPointer,
       "ciscoScsiTrnsptDevName": ciscoScsiTrnsptDevName,
       "ciscoScsiInitiator": ciscoScsiInitiator,
       "ciscoScsiIntrDevTable": ciscoScsiIntrDevTable,
       "ciscoScsiIntrDevEntry": ciscoScsiIntrDevEntry,
       "ciscoScsiIntrDevAccMode": ciscoScsiIntrDevAccMode,
       "ciscoScsiIntrDevOutResets": ciscoScsiIntrDevOutResets,
       "ciscoScsiIntrPrtTable": ciscoScsiIntrPrtTable,
       "ciscoScsiIntrPrtEntry": ciscoScsiIntrPrtEntry,
       "ciscoScsiIntrPrtName": ciscoScsiIntrPrtName,
       "ciscoScsiIntrPrtIdentifier": ciscoScsiIntrPrtIdentifier,
       "ciscoScsiIntrPrtOutCommands": ciscoScsiIntrPrtOutCommands,
       "ciscoScsiIntrPrtWrMegaBytes": ciscoScsiIntrPrtWrMegaBytes,
       "ciscoScsiIntrPrtReadMegaBytes": ciscoScsiIntrPrtReadMegaBytes,
       "ciscoScsiIntrPrtHSOutCommands": ciscoScsiIntrPrtHSOutCommands,
       "ciscoScsiRemoteTarget": ciscoScsiRemoteTarget,
       "ciscoScsiDscTgtTable": ciscoScsiDscTgtTable,
       "ciscoScsiDscTgtEntry": ciscoScsiDscTgtEntry,
       "ciscoScsiDscTgtIntrPortIndex": ciscoScsiDscTgtIntrPortIndex,
       "ciscoScsiDscTgtIndex": ciscoScsiDscTgtIndex,
       "ciscoScsiDscTgtDevOrPort": ciscoScsiDscTgtDevOrPort,
       "ciscoScsiDscTgtName": ciscoScsiDscTgtName,
       "ciscoScsiDscTgtConfigured": ciscoScsiDscTgtConfigured,
       "ciscoScsiDscTgtDiscovered": ciscoScsiDscTgtDiscovered,
       "ciscoScsiDscTgtInCommands": ciscoScsiDscTgtInCommands,
       "ciscoScsiDscTgtWrMegaBytes": ciscoScsiDscTgtWrMegaBytes,
       "ciscoScsiDscTgtReadMegaBytes": ciscoScsiDscTgtReadMegaBytes,
       "ciscoScsiDscTgtHSInCommands": ciscoScsiDscTgtHSInCommands,
       "ciscoScsiDscTgtLastCreation": ciscoScsiDscTgtLastCreation,
       "ciscoScsiDscTgtRowStatus": ciscoScsiDscTgtRowStatus,
       "ciscoScsiDscLunTable": ciscoScsiDscLunTable,
       "ciscoScsiDscLunEntry": ciscoScsiDscLunEntry,
       "ciscoScsiDscLunIndex": ciscoScsiDscLunIndex,
       "ciscoScsiDscLunLun": ciscoScsiDscLunLun,
       "ciscoScsiDscLunIdTable": ciscoScsiDscLunIdTable,
       "ciscoScsiDscLunIdEntry": ciscoScsiDscLunIdEntry,
       "ciscoScsiDscLunIdIndex": ciscoScsiDscLunIdIndex,
       "ciscoScsiDscLunIdCodeSet": ciscoScsiDscLunIdCodeSet,
       "ciscoScsiDscLunIdAssociation": ciscoScsiDscLunIdAssociation,
       "ciscoScsiDscLunIdType": ciscoScsiDscLunIdType,
       "ciscoScsiDscLunIdValue": ciscoScsiDscLunIdValue,
       "ciscoScsiAttTgtPortTable": ciscoScsiAttTgtPortTable,
       "ciscoScsiAttTgtPortEntry": ciscoScsiAttTgtPortEntry,
       "ciscoScsiAttTgtPortIndex": ciscoScsiAttTgtPortIndex,
       "ciscoScsiAttTgtPortDscTgtIdx": ciscoScsiAttTgtPortDscTgtIdx,
       "ciscoScsiAttTgtPortName": ciscoScsiAttTgtPortName,
       "ciscoScsiAttTgtPortIdentifier": ciscoScsiAttTgtPortIdentifier,
       "ciscoScsiTarget": ciscoScsiTarget,
       "ciscoScsiTgtDevTable": ciscoScsiTgtDevTable,
       "ciscoScsiTgtDevEntry": ciscoScsiTgtDevEntry,
       "ciscoScsiTgtDevNumberOfLUs": ciscoScsiTgtDevNumberOfLUs,
       "ciscoScsiTgtDeviceStatus": ciscoScsiTgtDeviceStatus,
       "ciscoScsiTgtDevNonAccLUs": ciscoScsiTgtDevNonAccLUs,
       "ciscoScsiTgtPortTable": ciscoScsiTgtPortTable,
       "ciscoScsiTgtPortEntry": ciscoScsiTgtPortEntry,
       "ciscoScsiTgtPortName": ciscoScsiTgtPortName,
       "ciscoScsiTgtPortIdentifier": ciscoScsiTgtPortIdentifier,
       "ciscoScsiTgtPortInCommands": ciscoScsiTgtPortInCommands,
       "ciscoScsiTgtPortWrMegaBytes": ciscoScsiTgtPortWrMegaBytes,
       "ciscoScsiTgtPortReadMegaBytes": ciscoScsiTgtPortReadMegaBytes,
       "ciscoScsiTgtPortHSInCommands": ciscoScsiTgtPortHSInCommands,
       "ciscoScsiRemoteInitiators": ciscoScsiRemoteInitiators,
       "ciscoScsiAuthorizedIntrTable": ciscoScsiAuthorizedIntrTable,
       "ciscoScsiAuthorizedIntrEntry": ciscoScsiAuthorizedIntrEntry,
       "ciscoScsiAuthIntrTgtPortIndex": ciscoScsiAuthIntrTgtPortIndex,
       "ciscoScsiAuthIntrIndex": ciscoScsiAuthIntrIndex,
       "ciscoScsiAuthIntrDevOrPort": ciscoScsiAuthIntrDevOrPort,
       "ciscoScsiAuthIntrName": ciscoScsiAuthIntrName,
       "ciscoScsiAuthIntrLunMapIndex": ciscoScsiAuthIntrLunMapIndex,
       "ciscoScsiAuthIntrAttachedTimes": ciscoScsiAuthIntrAttachedTimes,
       "ciscoScsiAuthIntrOutCommands": ciscoScsiAuthIntrOutCommands,
       "ciscoScsiAuthIntrReadMegaBytes": ciscoScsiAuthIntrReadMegaBytes,
       "ciscoScsiAuthIntrWrMegaBytes": ciscoScsiAuthIntrWrMegaBytes,
       "ciscoScsiAuthIntrHSOutCommands": ciscoScsiAuthIntrHSOutCommands,
       "ciscoScsiAuthIntrLastCreation": ciscoScsiAuthIntrLastCreation,
       "ciscoScsiAuthIntrRowStatus": ciscoScsiAuthIntrRowStatus,
       "ciscoScsiAttIntrPrtTable": ciscoScsiAttIntrPrtTable,
       "ciscoScsiAttIntrPrtEntry": ciscoScsiAttIntrPrtEntry,
       "ciscoScsiAttIntrPrtIdx": ciscoScsiAttIntrPrtIdx,
       "ciscoScsiAttIntrPrtAuthIntrIdx": ciscoScsiAttIntrPrtAuthIntrIdx,
       "ciscoScsiAttIntrPrtName": ciscoScsiAttIntrPrtName,
       "ciscoScsiAttIntrPrtId": ciscoScsiAttIntrPrtId,
       "ciscoScsiLogicalUnit": ciscoScsiLogicalUnit,
       "ciscoScsiLuTable": ciscoScsiLuTable,
       "ciscoScsiLuEntry": ciscoScsiLuEntry,
       "ciscoScsiLuIndex": ciscoScsiLuIndex,
       "ciscoScsiLuDefaultLun": ciscoScsiLuDefaultLun,
       "ciscoScsiLuWwnName": ciscoScsiLuWwnName,
       "ciscoScsiLuVendorId": ciscoScsiLuVendorId,
       "ciscoScsiLuProductId": ciscoScsiLuProductId,
       "ciscoScsiLuRevisionId": ciscoScsiLuRevisionId,
       "ciscoScsiLuPeripheralType": ciscoScsiLuPeripheralType,
       "ciscoScsiLuStatus": ciscoScsiLuStatus,
       "ciscoScsiLuState": ciscoScsiLuState,
       "ciscoScsiLuInCommands": ciscoScsiLuInCommands,
       "ciscoScsiLuReadMegaBytes": ciscoScsiLuReadMegaBytes,
       "ciscoScsiLuWrittenMegaBytes": ciscoScsiLuWrittenMegaBytes,
       "ciscoScsiLuInResets": ciscoScsiLuInResets,
       "ciscoScsiLuOutQueueFullStatus": ciscoScsiLuOutQueueFullStatus,
       "ciscoScsiLuHSInCommands": ciscoScsiLuHSInCommands,
       "ciscoScsiLuIdTable": ciscoScsiLuIdTable,
       "ciscoScsiLuIdEntry": ciscoScsiLuIdEntry,
       "ciscoScsiLuIdIndex": ciscoScsiLuIdIndex,
       "ciscoScsiLuIdCodeSet": ciscoScsiLuIdCodeSet,
       "ciscoScsiLuIdAssociation": ciscoScsiLuIdAssociation,
       "ciscoScsiLuIdType": ciscoScsiLuIdType,
       "ciscoScsiLuIdValue": ciscoScsiLuIdValue,
       "ciscoScsiLunMapTable": ciscoScsiLunMapTable,
       "ciscoScsiLunMapEntry": ciscoScsiLunMapEntry,
       "ciscoScsiLunMapIndex": ciscoScsiLunMapIndex,
       "ciscoScsiLunMapLun": ciscoScsiLunMapLun,
       "ciscoScsiLunMapLuIndex": ciscoScsiLunMapLuIndex,
       "ciscoScsiLunMapRowStatus": ciscoScsiLunMapRowStatus,
       "ciscoScsiNotification": ciscoScsiNotification,
       "ciscoScsiNotifications": ciscoScsiNotifications,
       "ciscoScsiTgtDevStatusChanged": ciscoScsiTgtDevStatusChanged,
       "ciscoScsiLuStatusChanged": ciscoScsiLuStatusChanged,
       "ciscoScsiConformance": ciscoScsiConformance,
       "ciscoScsiCompliances": ciscoScsiCompliances,
       "ciscoScsiCompliance": ciscoScsiCompliance,
       "ciscoScsiGroups": ciscoScsiGroups,
       "ciscoScsiDeviceGroup": ciscoScsiDeviceGroup,
       "ciscoScsiInitiatorGroup": ciscoScsiInitiatorGroup,
       "ciscoScsiDiscoveryGroup": ciscoScsiDiscoveryGroup,
       "ciscoScsiTargetGroup": ciscoScsiTargetGroup,
       "ciscoScsiLunMapGroup": ciscoScsiLunMapGroup,
       "ciscoScsiTargetStatsGroup": ciscoScsiTargetStatsGroup,
       "ciscoScsiTargetHSStatsGroup": ciscoScsiTargetHSStatsGroup,
       "ciscoScsiLunMapStatsGroup": ciscoScsiLunMapStatsGroup,
       "ciscoScsiLunMapHSStatsGroup": ciscoScsiLunMapHSStatsGroup,
       "ciscoScsiInitiatorStatsGroup": ciscoScsiInitiatorStatsGroup,
       "ciscoScsiInitiatorHSStatsGroup": ciscoScsiInitiatorHSStatsGroup,
       "ciscoScsiDiscoveryStatsGroup": ciscoScsiDiscoveryStatsGroup,
       "ciscoScsiDiscoveryHSStatsGroup": ciscoScsiDiscoveryHSStatsGroup,
       "ciscoScsiDeviceStatGroup": ciscoScsiDeviceStatGroup,
       "ciscoScsiNotifGroup": ciscoScsiNotifGroup}
)
