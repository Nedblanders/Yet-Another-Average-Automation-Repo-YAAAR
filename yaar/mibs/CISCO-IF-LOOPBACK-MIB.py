# SNMP MIB module (CISCO-IF-LOOPBACK-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IF-LOOPBACK-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:57 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoIfLoopbackMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399)
)
if mibBuilder.loadTexts:
    ciscoIfLoopbackMIB.setRevisions(
        ("2001-11-15 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIfLoopbackMIB.setLastUpdated("200111150000Z")
if mibBuilder.loadTexts:
    ciscoIfLoopbackMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIfLoopbackMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoIfLoopbackMIB.setDescription("The MIB module to configure the loopback on certain interfaces in ifTable with ifType ds1/e1, ds3/e3, ds0 etc.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIfLoopbackMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIfLoopbackMIBObjects = _CiscoIfLoopbackMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 1)
)
_CiscoIfLoopbackConfig_ObjectIdentity = ObjectIdentity
ciscoIfLoopbackConfig = _CiscoIfLoopbackConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 1, 1)
)
_CifLConfTable_Object = MibTable
cifLConfTable = _CifLConfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cifLConfTable.setStatus("current")
if mibBuilder.loadTexts:
    cifLConfTable.setDescription("This table contains configuration, control and status parameters for performing loopback on an interface in the ifTable. ")
_CifLConfEntry_Object = MibTableRow
cifLConfEntry = _CifLConfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 1, 1, 1, 1)
)
cifLConfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cifLConfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cifLConfEntry.setDescription("An entry can be created or deleted in this table for an entry in the ifTable. An entry created in this table puts the interface specified by ifIndex in loopback state. An entry deleted from this table removes the loopback from the interface specified by ifIndex. The ifIndex refers to a unique value for an interface in the ifTable. Entry is deleted from this table if corresponding ifTable entry is deleted. ")


class _CifLLoopback_Type(Integer32):
    """Custom type cifLLoopback based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("farEndLineLoopback", 1),
          ("farEndPayloadLoopback", 2),
          ("remoteLineLoopback", 3),
          ("remotePayloadLoopback", 4),
          ("localLoopback", 5))
    )


_CifLLoopback_Type.__name__ = "Integer32"
_CifLLoopback_Object = MibTableColumn
cifLLoopback = _CifLLoopback_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 1, 1, 1, 1, 1),
    _CifLLoopback_Type()
)
cifLLoopback.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifLLoopback.setStatus("current")
if mibBuilder.loadTexts:
    cifLLoopback.setDescription("This object specifies the type of loopback to be established. This object is required in order to complete the creation of a row in this table. It cannot be modified when the cifLRowStatus is active(1). Possible values are : farEndLineLoopback(1): This loopback occurs at the CPE upon receiving a special code from the device which initiates the loopback. Upon receiving the loop activation request code, CPE enters a Line loop mode in which it returns the entire line back to the initiator. The CPE will continue to return the data back to the initiator until it receives a loopback deactivation request code. farEndPayloadLoopback(2): This loopback occurs at the CPE upon receiving a special code from the device which initiates the loopback. Upon receiving the loop activation request code, CPE enters a Payload loop mode in which it returns the Payload of the received data back to the initiator. The CPE will continue to return the data back to the initiator until it receives loopback deactivation request code. remoteLineLoopback(3): This loopback is established at the Near-end. In this loopback the entire line is looped back to the Far-end with a) bit-sequence integrity maintained, b) no change in framing, and c) no removal of bi- polar violations. remotePayloadLoopback(4): This loopback is established at the Near-end. In this loopback the signal that is returned to the Far-end consists of the payload of the received signal (with bit sequence integrity retained) and newly generated framing information. localLoopback(5): This is also known as metallic loopback. This loopback is used for checking the internal circuitry of the T3/E3, T1/E1 device. Only for physical lines. ")


class _CifLLoopbackStatus_Type(Integer32):
    """Custom type cifLLoopbackStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("completed", 1),
          ("inProgress", 2),
          ("clockOutOfSync", 3),
          ("failed", 4))
    )


_CifLLoopbackStatus_Type.__name__ = "Integer32"
_CifLLoopbackStatus_Object = MibTableColumn
cifLLoopbackStatus = _CifLLoopbackStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 1, 1, 1, 1, 2),
    _CifLLoopbackStatus_Type()
)
cifLLoopbackStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cifLLoopbackStatus.setStatus("current")
if mibBuilder.loadTexts:
    cifLLoopbackStatus.setDescription("This object shows the current status of loopback. The value for this object is valid only when cifLRowStatus is active(1). Possible values for this object: completed(1): Loopback is successfully completed. inProgress(2): loop up or loop down in progress. clockOutOfSync(3): When the send and receive clocks are not synchronized. failed(4) : Loopback failed. ")


class _CifLFELoopbackDeviceAndCode_Type(Integer32):
    """Custom type cifLFELoopbackDeviceAndCode based on Integer32"""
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
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17)
        )
    )
    namedValues = NamedValues(
        *(("nonLatchOCUwith1", 1),
          ("nonLatchOCUwithout1", 2),
          ("nonLatchCSU", 3),
          ("nonLatchDSU", 4),
          ("latchDS0Drop", 5),
          ("latchDS0Line", 6),
          ("latchOCU", 7),
          ("latchCSU", 8),
          ("latchDSU", 9),
          ("latchHL96", 10),
          ("v54PN127Polynomial", 11),
          ("lineInband", 12),
          ("lineLoopbackESF", 13),
          ("payloadLoopbackESF", 14),
          ("noCode", 15),
          ("lineLoopbackFEAC", 16),
          ("smartJackInband", 17))
    )


_CifLFELoopbackDeviceAndCode_Type.__name__ = "Integer32"
_CifLFELoopbackDeviceAndCode_Object = MibTableColumn
cifLFELoopbackDeviceAndCode = _CifLFELoopbackDeviceAndCode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 1, 1, 1, 1, 3),
    _CifLFELoopbackDeviceAndCode_Type()
)
cifLFELoopbackDeviceAndCode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifLFELoopbackDeviceAndCode.setStatus("current")
if mibBuilder.loadTexts:
    cifLFELoopbackDeviceAndCode.setDescription("This object specifies the type of the end device and the type of mechanism used to establish the loopback. Loopback type may not be modified once the farend loopback is established. Latching Loopback: Latching Loopback is appropriate with 64 kbit/s DS0-A rate. Once invoked by a specific activation sequence, it typically remains in effect until released by another specific code sequence. non-latching loopback: Non latching activation involves continuous transmission of loopback command codes, followed by test data interspersed with command codes. nonLatchOCUwithOneDevice(1): Non-latching OCU with one device. nonLatchOCUwithChainDevices(2): Non-latching OCU with chain of devices. nonLatchCSU(3): Non-latching CSU. nonLatchDSU(4): Non-latching DSU. latchDS0Drop(5): Latching DS0-DP Drop device. latchDS0Line(6): Latching DS0-DP line device. latchOCU(7): Latching OCU. latchCSU(8): Latching CSU. latchDSU(9): Latching DSU. latchDSU(9): Latching DSU . latchHL96(10): Latching HL96 device. v54PN127Polynomial(8): For fractional T1. This loopback is based on CCITT-ITU V.54 and is used to place either a single DS0 or a DS0 Bundle(N*DS0) in loopback mode. lineInband(12): This is used to loop back the entire T1 line at the far end. This is a repeating 5-bit pattern(00001), i.e. 00001000010001.... lineLoopbackESF(13): This loopback results in a full 1.544Mbit/s loopback of the incoming signal at the far end. The loopback is activated (latched) and deactivated by a bit sequence defined in ANSI T1.403 - 1995. This corresponds to Facility Data Link (FDL) loopbacks on a T1 channel. This causes a repeating, 16-bit ESF data link code word (00001110 11111111) to be sent to the remote end requesting that it enter into a network line loopback. payloadLoopbackESF(14): This loopback results in 1.536 Mbit/s loopback of the payload of the incoming signal at the far end. The loopback is activated(latched) and deactivated by a bit sequence defined in ANSI T1.403 - 1995. This corresponds to Facility Data Link (FDL) loopbacks on a T1 channel. This causes a repeating, 16-bit ESF data link code word (00010100 11111111) to be sent to the remote end requesting that it enter into a network payload loopback. noCode (15): LoopBack is on this device - NearEnd. lineLoopbackFEAC(16): The FEAC channel is used to request a line loopback at the Far-end. Loopback activate and de-activate are specified using the code-words specified in ANSI T1.404-1994. smartJackInband(17): Inband loop code for SmartJack (a Telco owned device that represents the demarcation point of T1 service), Ref: TR-TSY-000312")
_CifLRowStatus_Type = RowStatus
_CifLRowStatus_Object = MibTableColumn
cifLRowStatus = _CifLRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 1, 1, 1, 1, 4),
    _CifLRowStatus_Type()
)
cifLRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cifLRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cifLRowStatus.setDescription("This object is used for creating a new row or delete an existing row in this table. In order to successfully create a row and set the value of this object to active(1), cifLLoopback and cifLFELoopbackDeviceAndCode must be set with desired values. The value of this object can be set to notInService(2) to disable the loopback. ")
_CiscoIfLoopbackMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIfLoopbackMIBConformance = _CiscoIfLoopbackMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 8)
)
_CiscoIfLoopbackMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIfLoopbackMIBCompliances = _CiscoIfLoopbackMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 8, 1)
)
_CiscoIfLoopbackMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIfLoopbackMIBGroups = _CiscoIfLoopbackMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 8, 2)
)

# Managed Objects groups

ciscoIfLoopbackGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 8, 2, 1)
)
ciscoIfLoopbackGroup.setObjects(
      *(("CISCO-IF-LOOPBACK-MIB", "cifLLoopback"),
        ("CISCO-IF-LOOPBACK-MIB", "cifLLoopbackStatus"),
        ("CISCO-IF-LOOPBACK-MIB", "cifLFELoopbackDeviceAndCode"),
        ("CISCO-IF-LOOPBACK-MIB", "cifLRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoIfLoopbackGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIfLoopbackGroup.setDescription("Collection of objects related to Loopback Configuration and Loopback status.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIfLoopbackMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 9399, 8, 1, 1)
)
ciscoIfLoopbackMIBCompliance.setObjects(
    ("CISCO-IF-LOOPBACK-MIB", "ciscoIfLoopbackGroup")
)
if mibBuilder.loadTexts:
    ciscoIfLoopbackMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIfLoopbackMIBCompliance.setDescription("The Compliance statement for cisco BERT management group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IF-LOOPBACK-MIB",
    **{"ciscoIfLoopbackMIB": ciscoIfLoopbackMIB,
       "ciscoIfLoopbackMIBObjects": ciscoIfLoopbackMIBObjects,
       "ciscoIfLoopbackConfig": ciscoIfLoopbackConfig,
       "cifLConfTable": cifLConfTable,
       "cifLConfEntry": cifLConfEntry,
       "cifLLoopback": cifLLoopback,
       "cifLLoopbackStatus": cifLLoopbackStatus,
       "cifLFELoopbackDeviceAndCode": cifLFELoopbackDeviceAndCode,
       "cifLRowStatus": cifLRowStatus,
       "ciscoIfLoopbackMIBConformance": ciscoIfLoopbackMIBConformance,
       "ciscoIfLoopbackMIBCompliances": ciscoIfLoopbackMIBCompliances,
       "ciscoIfLoopbackMIBCompliance": ciscoIfLoopbackMIBCompliance,
       "ciscoIfLoopbackMIBGroups": ciscoIfLoopbackMIBGroups,
       "ciscoIfLoopbackGroup": ciscoIfLoopbackGroup}
)
