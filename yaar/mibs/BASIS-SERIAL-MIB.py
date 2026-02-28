# SNMP MIB module (BASIS-SERIAL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\BASIS-SERIAL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:45 2026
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

(basisLines,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "basisLines")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

basisSerialMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 69)
)
if mibBuilder.loadTexts:
    basisSerialMIB.setRevisions(
        ("2003-05-03 00:00",)
    )
if mibBuilder.loadTexts:
    basisSerialMIB.setLastUpdated("200305030000Z")
if mibBuilder.loadTexts:
    basisSerialMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    basisSerialMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    basisSerialMIB.setDescription("The MIB module to configure serial ports in Processor Module and different Service Modules(cards) in MGX8850,MGX8250 and MGX8220 ATM Edge switches.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_SerialInterface_ObjectIdentity = ObjectIdentity
serialInterface = _SerialInterface_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 1)
)
_SerialInterfaceTable_Object = MibTable
serialInterfaceTable = _SerialInterfaceTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 1, 1)
)
if mibBuilder.loadTexts:
    serialInterfaceTable.setStatus("current")
if mibBuilder.loadTexts:
    serialInterfaceTable.setDescription("This table represents Physical serial interfaces in the module.")
_SerialInterfaceEntry_Object = MibTableRow
serialInterfaceEntry = _SerialInterfaceEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 1, 1, 1)
)
serialInterfaceEntry.setIndexNames(
    (0, "BASIS-SERIAL-MIB", "serialPortNum"),
)
if mibBuilder.loadTexts:
    serialInterfaceEntry.setStatus("current")
if mibBuilder.loadTexts:
    serialInterfaceEntry.setDescription("An entry for each serial interface. Each entry contains information on port type, port speed.")


class _SerialPortNum_Type(Integer32):
    """Custom type serialPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2),
    )


_SerialPortNum_Type.__name__ = "Integer32"
_SerialPortNum_Object = MibTableColumn
serialPortNum = _SerialPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 1, 1, 1, 1),
    _SerialPortNum_Type()
)
serialPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    serialPortNum.setStatus("current")
if mibBuilder.loadTexts:
    serialPortNum.setDescription("This object identifies the serial port number. The value 1 is used for Console Port. The Console Port is also known as control port(CP). The value 2 is used for Maintenance Port and this can be used as SLIP (Serial Line Internet Protocol) interface. The Maintenance Port is also known as Modem Port(MP).")


class _SerialPortType_Type(Integer32):
    """Custom type serialPortType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("main", 1),
          ("debug", 2))
    )


_SerialPortType_Type.__name__ = "Integer32"
_SerialPortType_Object = MibTableColumn
serialPortType = _SerialPortType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 1, 1, 1, 2),
    _SerialPortType_Type()
)
serialPortType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    serialPortType.setStatus("current")
if mibBuilder.loadTexts:
    serialPortType.setDescription("This object identifies the type of port. main(1) : This is applicable for Maintenance Port debug(2) : This is applicable for Console Port.")


class _SerialPortEnable_Type(Integer32):
    """Custom type serialPortEnable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("enable", 2))
    )


_SerialPortEnable_Type.__name__ = "Integer32"
_SerialPortEnable_Object = MibTableColumn
serialPortEnable = _SerialPortEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 1, 1, 1, 3),
    _SerialPortEnable_Type()
)
serialPortEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    serialPortEnable.setStatus("current")
if mibBuilder.loadTexts:
    serialPortEnable.setDescription("This object is used for enabling/disabling serial port.")


class _SerialPortbps_Type(Integer32):
    """Custom type serialPortbps based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("bps9600", 1),
          ("bps2400", 2),
          ("bps19200", 3))
    )


_SerialPortbps_Type.__name__ = "Integer32"
_SerialPortbps_Object = MibTableColumn
serialPortbps = _SerialPortbps_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 1, 1, 1, 4),
    _SerialPortbps_Type()
)
serialPortbps.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    serialPortbps.setStatus("current")
if mibBuilder.loadTexts:
    serialPortbps.setDescription("This object identifies the baud rate of the ports.")


class _SerialPortNumOfValidEntries_Type(Integer32):
    """Custom type serialPortNumOfValidEntries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2),
    )


_SerialPortNumOfValidEntries_Type.__name__ = "Integer32"
_SerialPortNumOfValidEntries_Object = MibScalar
serialPortNumOfValidEntries = _SerialPortNumOfValidEntries_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 4, 1, 2),
    _SerialPortNumOfValidEntries_Type()
)
serialPortNumOfValidEntries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    serialPortNumOfValidEntries.setStatus("current")
if mibBuilder.loadTexts:
    serialPortNumOfValidEntries.setDescription("This object contains number of serial ports. This identifies the number of entries in serialInterfacetable.")
_BasisSerialMIBConformance_ObjectIdentity = ObjectIdentity
basisSerialMIBConformance = _BasisSerialMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 69, 2)
)
_BasisSerialMIBGroups_ObjectIdentity = ObjectIdentity
basisSerialMIBGroups = _BasisSerialMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 69, 2, 1)
)
_BasisSerialMIBCompliances_ObjectIdentity = ObjectIdentity
basisSerialMIBCompliances = _BasisSerialMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 69, 2, 2)
)

# Managed Objects groups

basisSerialConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 69, 2, 1, 1)
)
basisSerialConfGroup.setObjects(
      *(("BASIS-SERIAL-MIB", "serialPortNumOfValidEntries"),
        ("BASIS-SERIAL-MIB", "serialPortNum"),
        ("BASIS-SERIAL-MIB", "serialPortType"),
        ("BASIS-SERIAL-MIB", "serialPortEnable"),
        ("BASIS-SERIAL-MIB", "serialPortbps"))
)
if mibBuilder.loadTexts:
    basisSerialConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    basisSerialConfGroup.setDescription("The collection of objects which are used to represent serial ports.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

basisSerialCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 69, 2, 2, 1)
)
basisSerialCompliance.setObjects(
    ("BASIS-SERIAL-MIB", "basisSerialConfGroup")
)
if mibBuilder.loadTexts:
    basisSerialCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    basisSerialCompliance.setDescription("The compliance statement for objects related to Serial Ports.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "BASIS-SERIAL-MIB",
    **{"serialInterface": serialInterface,
       "serialInterfaceTable": serialInterfaceTable,
       "serialInterfaceEntry": serialInterfaceEntry,
       "serialPortNum": serialPortNum,
       "serialPortType": serialPortType,
       "serialPortEnable": serialPortEnable,
       "serialPortbps": serialPortbps,
       "serialPortNumOfValidEntries": serialPortNumOfValidEntries,
       "basisSerialMIB": basisSerialMIB,
       "basisSerialMIBConformance": basisSerialMIBConformance,
       "basisSerialMIBGroups": basisSerialMIBGroups,
       "basisSerialConfGroup": basisSerialConfGroup,
       "basisSerialMIBCompliances": basisSerialMIBCompliances,
       "basisSerialCompliance": basisSerialCompliance}
)
