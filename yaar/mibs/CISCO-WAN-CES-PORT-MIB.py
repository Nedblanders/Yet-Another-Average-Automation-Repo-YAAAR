# SNMP MIB module (CISCO-WAN-CES-PORT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-CES-PORT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:07 2026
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

(circuitEmulation,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "circuitEmulation")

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

ciscoWanCesPortMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 40)
)
if mibBuilder.loadTexts:
    ciscoWanCesPortMIB.setRevisions(
        ("2002-11-13 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoWanCesPortMIB.setLastUpdated("200211130000Z")
if mibBuilder.loadTexts:
    ciscoWanCesPortMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanCesPortMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanCesPortMIB.setDescription("The MIB module to configure the Circuit Emulation Service(CES) ports.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CesmPort_ObjectIdentity = ObjectIdentity
cesmPort = _CesmPort_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1)
)
_CesmPortCnfGrp_ObjectIdentity = ObjectIdentity
cesmPortCnfGrp = _CesmPortCnfGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1)
)
_CesmPortCnfGrpTable_Object = MibTable
cesmPortCnfGrpTable = _CesmPortCnfGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cesmPortCnfGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    cesmPortCnfGrpTable.setDescription("The config table is for CES logical port. This is used for configuring the port type and number of DS0s and number of Subcircuits in DS0 on the CES port.")
_CesmPortCnfGrpEntry_Object = MibTableRow
cesmPortCnfGrpEntry = _CesmPortCnfGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1)
)
cesmPortCnfGrpEntry.setIndexNames(
    (0, "CISCO-WAN-CES-PORT-MIB", "cesPortNum"),
)
if mibBuilder.loadTexts:
    cesmPortCnfGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    cesmPortCnfGrpEntry.setDescription("An entry for each logical port. Each entry contains information on the port type, DS0s configured and number of DS0 subcircuits.")


class _CesPortNum_Type(Integer32):
    """Custom type cesPortNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2048),
    )


_CesPortNum_Type.__name__ = "Integer32"
_CesPortNum_Object = MibTableColumn
cesPortNum = _CesPortNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 1),
    _CesPortNum_Type()
)
cesPortNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortNum.setStatus("current")
if mibBuilder.loadTexts:
    cesPortNum.setDescription("This object identifies the logical port number. The range support depends upon the type of the service module(Card). - 8 port T1 Card, range is 1..192. - 8 port E1 Card, range is 1..248. - 1 port T3 Card, range is 1..1. Range is caclulated as follows. This can be used for calculating the range for other type of cards. For T1 Card: (24 * Number of T1 Ports) For E1 Card: (31 * Number of E1 Ports).")


class _CesPortRowStatus_Type(Integer32):
    """Custom type cesPortRowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("add", 1),
          ("del", 2),
          ("mod", 3))
    )


_CesPortRowStatus_Type.__name__ = "Integer32"
_CesPortRowStatus_Object = MibTableColumn
cesPortRowStatus = _CesPortRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 2),
    _CesPortRowStatus_Type()
)
cesPortRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesPortRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cesPortRowStatus.setDescription("This variable enables or modifies the port 1 - add : Add a logical port 2 - del : Delete a logical port 3 - mod : Modify a logical port.")


class _CesPortLineNum_Type(Integer32):
    """Custom type cesPortLineNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 128),
    )


_CesPortLineNum_Type.__name__ = "Integer32"
_CesPortLineNum_Object = MibTableColumn
cesPortLineNum = _CesPortLineNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 3),
    _CesPortLineNum_Type()
)
cesPortLineNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesPortLineNum.setStatus("current")
if mibBuilder.loadTexts:
    cesPortLineNum.setDescription("This object represents the line number to which this port is associated. The supported range depends upon the type of service module(card).")


class _CesPortType_Type(Integer32):
    """Custom type cesPortType based on Integer32"""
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
        *(("structured", 1),
          ("unstructured", 2),
          ("framingOnVcDisconnect", 3),
          ("strau", 4))
    )


_CesPortType_Type.__name__ = "Integer32"
_CesPortType_Object = MibTableColumn
cesPortType = _CesPortType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 4),
    _CesPortType_Type()
)
cesPortType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesPortType.setStatus("current")
if mibBuilder.loadTexts:
    cesPortType.setDescription("This object represents port type whether it is carrying subrate circuits. structured : This is for SDT(Structured Data Transfer). This type of port supports following features: * intended to emulate point-to-point fractional DS1 or E1 circuit. * Synchronous timing * Fractional(Nx64 Kbps)DS1/E1 service (Contiguous timeslots only).You can map an Nx64 Kbps channel to any Virtual Channel(VC). unstructured : This is for unstructured data transfer(UDT) All the DS0 time slots are allocated. This type of port supports following features: * intended to emulate point-to-point DS1 or E1 circuit. * Synchronous and Asynchronous timing framingOnVcDisconnect : similar to unstructured during normal operation. In case of channel failure line data will be looped back towards line. strau : only one DS0 time slot is allocated. The value strau(4) value is not supported in CESM-8T1/E1 or CESM-T3E3. CESM-T3E3 card supports value unstructured(2) only.")


class _CesPortDs0ConfigBitMap_Type(Integer32):
    """Custom type cesPortDs0ConfigBitMap based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CesPortDs0ConfigBitMap_Type.__name__ = "Integer32"
_CesPortDs0ConfigBitMap_Object = MibTableColumn
cesPortDs0ConfigBitMap = _CesPortDs0ConfigBitMap_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 5),
    _CesPortDs0ConfigBitMap_Type()
)
cesPortDs0ConfigBitMap.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesPortDs0ConfigBitMap.setStatus("current")
if mibBuilder.loadTexts:
    cesPortDs0ConfigBitMap.setDescription("This represents bit map of DS0s for a line which are used to form this logical port. Bit 0 represents DS0-1.")


class _CesPortNumOfDs0Slot_Type(Integer32):
    """Custom type cesPortNumOfDs0Slot based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CesPortNumOfDs0Slot_Type.__name__ = "Integer32"
_CesPortNumOfDs0Slot_Object = MibTableColumn
cesPortNumOfDs0Slot = _CesPortNumOfDs0Slot_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 6),
    _CesPortNumOfDs0Slot_Type()
)
cesPortNumOfDs0Slot.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesPortNumOfDs0Slot.setStatus("current")
if mibBuilder.loadTexts:
    cesPortNumOfDs0Slot.setDescription("This represents number of DS0 time slots configured to this Port. If the cesPortType is strau(4), then this can not have more than 1 DS0 time slot.")


class _CesPortNumOfSCIPerDS0_Type(Integer32):
    """Custom type cesPortNumOfSCIPerDS0 based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 8),
    )


_CesPortNumOfSCIPerDS0_Type.__name__ = "Integer32"
_CesPortNumOfSCIPerDS0_Object = MibTableColumn
cesPortNumOfSCIPerDS0 = _CesPortNumOfSCIPerDS0_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 7),
    _CesPortNumOfSCIPerDS0_Type()
)
cesPortNumOfSCIPerDS0.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesPortNumOfSCIPerDS0.setStatus("current")
if mibBuilder.loadTexts:
    cesPortNumOfSCIPerDS0.setDescription("This object represents number of subcircuit in the DS0 time slot. This is applicable only when cesPortType is strau(4). 8 = there are 8 no .of 8kbps links (1 bit) 4 = there are 4 no .of 16kbps links (2 bit) 2 = there are 2 no .of 32kbps links (4 bit) Currently not supported in CESM-8.")


class _CesPortSpeed_Type(Integer32):
    """Custom type cesPortSpeed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 44736),
    )


_CesPortSpeed_Type.__name__ = "Integer32"
_CesPortSpeed_Object = MibTableColumn
cesPortSpeed = _CesPortSpeed_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 8),
    _CesPortSpeed_Type()
)
cesPortSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cesPortSpeed.setUnits("kbps")
if mibBuilder.loadTexts:
    cesPortSpeed.setDescription("This object identifies the configured speed of port. Max speed for T1 = 1544 Max speed for E1 = 2038 Max speed for T3 = 44736 Max speed for E3 = 34368.")


class _CesPortState_Type(Integer32):
    """Custom type cesPortState based on Integer32"""
    defaultValue = 1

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
        *(("notConfigured", 1),
          ("active", 2),
          ("remoteLoopback", 3),
          ("failedDueToLine", 4),
          ("failedDueToSignalling", 5),
          ("inactive", 6),
          ("inBert", 7),
          ("farEndRemoteLoopback", 8))
    )


_CesPortState_Type.__name__ = "Integer32"
_CesPortState_Object = MibTableColumn
cesPortState = _CesPortState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 9),
    _CesPortState_Type()
)
cesPortState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortState.setStatus("current")
if mibBuilder.loadTexts:
    cesPortState.setDescription("This variable indicates the state of the logical port. The possible values are : notConfigured (1) : Port is not configured active (2) : Port is in active state remoteLoopback (3) : Remote Loopback is set failedDueToLine(4) : Port failed due to some failure in physical line failedDueToSignalling(5) : Port failed due to some Signalling issues. inactive (6) : Port is not active inBert (7) : Bit Error Rate Test(BERT) in progress. farEndRemoteLoopback(8): Far End is in loopback.")


class _CesPortBERTEnable_Type(Integer32):
    """Custom type cesPortBERTEnable based on Integer32"""
    defaultValue = 1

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


_CesPortBERTEnable_Type.__name__ = "Integer32"
_CesPortBERTEnable_Object = MibTableColumn
cesPortBERTEnable = _CesPortBERTEnable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 1, 1, 10),
    _CesPortBERTEnable_Type()
)
cesPortBERTEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cesPortBERTEnable.setStatus("current")
if mibBuilder.loadTexts:
    cesPortBERTEnable.setDescription("This variable enables/disables BERT. This object is not supported in CESM-T3E3.")


class _CesPortNextAvailable_Type(Integer32):
    """Custom type cesPortNextAvailable based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2048),
    )


_CesPortNextAvailable_Type.__name__ = "Integer32"
_CesPortNextAvailable_Object = MibScalar
cesPortNextAvailable = _CesPortNextAvailable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 2),
    _CesPortNextAvailable_Type()
)
cesPortNextAvailable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortNextAvailable.setStatus("current")
if mibBuilder.loadTexts:
    cesPortNextAvailable.setDescription("This variable contains the next UNUSED logical port number of the possible 32 DS0s * n ports. This number can be used in channel config table, the cesportNextAvailable gets updated if the number gets used to create a logical port. A '0' indicates that no more ports are available.")


class _CesPortsUsedLine1_Type(Integer32):
    """Custom type cesPortsUsedLine1 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CesPortsUsedLine1_Type.__name__ = "Integer32"
_CesPortsUsedLine1_Object = MibScalar
cesPortsUsedLine1 = _CesPortsUsedLine1_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 3),
    _CesPortsUsedLine1_Type()
)
cesPortsUsedLine1.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortsUsedLine1.setStatus("current")
if mibBuilder.loadTexts:
    cesPortsUsedLine1.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1 This is for line 1")


class _CesPortsUsedLine2_Type(Integer32):
    """Custom type cesPortsUsedLine2 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CesPortsUsedLine2_Type.__name__ = "Integer32"
_CesPortsUsedLine2_Object = MibScalar
cesPortsUsedLine2 = _CesPortsUsedLine2_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 4),
    _CesPortsUsedLine2_Type()
)
cesPortsUsedLine2.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortsUsedLine2.setStatus("current")
if mibBuilder.loadTexts:
    cesPortsUsedLine2.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1 This is for line 2.")


class _CesPortsUsedLine3_Type(Integer32):
    """Custom type cesPortsUsedLine3 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CesPortsUsedLine3_Type.__name__ = "Integer32"
_CesPortsUsedLine3_Object = MibScalar
cesPortsUsedLine3 = _CesPortsUsedLine3_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 5),
    _CesPortsUsedLine3_Type()
)
cesPortsUsedLine3.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortsUsedLine3.setStatus("current")
if mibBuilder.loadTexts:
    cesPortsUsedLine3.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1 This is for line 3")


class _CesPortsUsedLine4_Type(Integer32):
    """Custom type cesPortsUsedLine4 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CesPortsUsedLine4_Type.__name__ = "Integer32"
_CesPortsUsedLine4_Object = MibScalar
cesPortsUsedLine4 = _CesPortsUsedLine4_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 6),
    _CesPortsUsedLine4_Type()
)
cesPortsUsedLine4.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortsUsedLine4.setStatus("current")
if mibBuilder.loadTexts:
    cesPortsUsedLine4.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1. This is for line 4")


class _CesPortsUsedLine5_Type(Integer32):
    """Custom type cesPortsUsedLine5 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CesPortsUsedLine5_Type.__name__ = "Integer32"
_CesPortsUsedLine5_Object = MibScalar
cesPortsUsedLine5 = _CesPortsUsedLine5_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 7),
    _CesPortsUsedLine5_Type()
)
cesPortsUsedLine5.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortsUsedLine5.setStatus("current")
if mibBuilder.loadTexts:
    cesPortsUsedLine5.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1 This is for line 5")


class _CesPortsUsedLine6_Type(Integer32):
    """Custom type cesPortsUsedLine6 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CesPortsUsedLine6_Type.__name__ = "Integer32"
_CesPortsUsedLine6_Object = MibScalar
cesPortsUsedLine6 = _CesPortsUsedLine6_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 8),
    _CesPortsUsedLine6_Type()
)
cesPortsUsedLine6.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortsUsedLine6.setStatus("current")
if mibBuilder.loadTexts:
    cesPortsUsedLine6.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1 This is for line 6")


class _CesPortsUsedLine7_Type(Integer32):
    """Custom type cesPortsUsedLine7 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CesPortsUsedLine7_Type.__name__ = "Integer32"
_CesPortsUsedLine7_Object = MibScalar
cesPortsUsedLine7 = _CesPortsUsedLine7_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 9),
    _CesPortsUsedLine7_Type()
)
cesPortsUsedLine7.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortsUsedLine7.setStatus("current")
if mibBuilder.loadTexts:
    cesPortsUsedLine7.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1 This is for line 7")


class _CesPortsUsedLine8_Type(Integer32):
    """Custom type cesPortsUsedLine8 based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 16777215),
    )


_CesPortsUsedLine8_Type.__name__ = "Integer32"
_CesPortsUsedLine8_Object = MibScalar
cesPortsUsedLine8 = _CesPortsUsedLine8_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 3, 1, 1, 10),
    _CesPortsUsedLine8_Type()
)
cesPortsUsedLine8.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cesPortsUsedLine8.setStatus("current")
if mibBuilder.loadTexts:
    cesPortsUsedLine8.setDescription("Each bits set represents a DS0 that is used by all the logical ports defined so far for that DS1, the most significant byte is invalid for DS1 This is for line 8")
_CiscoWanCesPortMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanCesPortMIBConformance = _CiscoWanCesPortMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 40, 2)
)
_CiscoWanCesPortMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanCesPortMIBGroups = _CiscoWanCesPortMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 40, 2, 1)
)
_CiscoWanCesPortMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanCesPortMIBCompliances = _CiscoWanCesPortMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 40, 2, 2)
)

# Managed Objects groups

ciscoWanCesPortsUsedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 40, 2, 1, 1)
)
ciscoWanCesPortsUsedGroup.setObjects(
    ("CISCO-WAN-CES-PORT-MIB", "cesPortNextAvailable")
)
if mibBuilder.loadTexts:
    ciscoWanCesPortsUsedGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanCesPortsUsedGroup.setDescription("The collection of objects which are applicable for general information about logical ports.")

ciscoWanCesPortConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 40, 2, 1, 2)
)
ciscoWanCesPortConfGroup.setObjects(
      *(("CISCO-WAN-CES-PORT-MIB", "cesPortNum"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortRowStatus"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortLineNum"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortType"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortDs0ConfigBitMap"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortNumOfDs0Slot"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortNumOfSCIPerDS0"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortSpeed"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortState"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortBERTEnable"))
)
if mibBuilder.loadTexts:
    ciscoWanCesPortConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanCesPortConfGroup.setDescription("The collection of objects which are used to represent Circuit Emulation Service Port information.")

ciscoWanCesPortDs0InDs1Group = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 40, 2, 1, 3)
)
ciscoWanCesPortDs0InDs1Group.setObjects(
      *(("CISCO-WAN-CES-PORT-MIB", "cesPortsUsedLine1"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortsUsedLine2"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortsUsedLine3"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortsUsedLine4"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortsUsedLine5"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortsUsedLine6"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortsUsedLine7"),
        ("CISCO-WAN-CES-PORT-MIB", "cesPortsUsedLine8"))
)
if mibBuilder.loadTexts:
    ciscoWanCesPortDs0InDs1Group.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanCesPortDs0InDs1Group.setDescription("The collection of objects related to information on DS0 time slots used in each DS1 line.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanCesPortCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 40, 2, 2, 1)
)
ciscoWanCesPortCompliance.setObjects(
      *(("CISCO-WAN-CES-PORT-MIB", "ciscoWanCesPortConfGroup"),
        ("CISCO-WAN-CES-PORT-MIB", "ciscoWanCesPortDs0InDs1Group"),
        ("CISCO-WAN-CES-PORT-MIB", "ciscoWanCesPortsUsedGroup"))
)
if mibBuilder.loadTexts:
    ciscoWanCesPortCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanCesPortCompliance.setDescription("The compliance statement for objects related to CES Logical Ports.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-CES-PORT-MIB",
    **{"cesmPort": cesmPort,
       "cesmPortCnfGrp": cesmPortCnfGrp,
       "cesmPortCnfGrpTable": cesmPortCnfGrpTable,
       "cesmPortCnfGrpEntry": cesmPortCnfGrpEntry,
       "cesPortNum": cesPortNum,
       "cesPortRowStatus": cesPortRowStatus,
       "cesPortLineNum": cesPortLineNum,
       "cesPortType": cesPortType,
       "cesPortDs0ConfigBitMap": cesPortDs0ConfigBitMap,
       "cesPortNumOfDs0Slot": cesPortNumOfDs0Slot,
       "cesPortNumOfSCIPerDS0": cesPortNumOfSCIPerDS0,
       "cesPortSpeed": cesPortSpeed,
       "cesPortState": cesPortState,
       "cesPortBERTEnable": cesPortBERTEnable,
       "cesPortNextAvailable": cesPortNextAvailable,
       "cesPortsUsedLine1": cesPortsUsedLine1,
       "cesPortsUsedLine2": cesPortsUsedLine2,
       "cesPortsUsedLine3": cesPortsUsedLine3,
       "cesPortsUsedLine4": cesPortsUsedLine4,
       "cesPortsUsedLine5": cesPortsUsedLine5,
       "cesPortsUsedLine6": cesPortsUsedLine6,
       "cesPortsUsedLine7": cesPortsUsedLine7,
       "cesPortsUsedLine8": cesPortsUsedLine8,
       "ciscoWanCesPortMIB": ciscoWanCesPortMIB,
       "ciscoWanCesPortMIBConformance": ciscoWanCesPortMIBConformance,
       "ciscoWanCesPortMIBGroups": ciscoWanCesPortMIBGroups,
       "ciscoWanCesPortsUsedGroup": ciscoWanCesPortsUsedGroup,
       "ciscoWanCesPortConfGroup": ciscoWanCesPortConfGroup,
       "ciscoWanCesPortDs0InDs1Group": ciscoWanCesPortDs0InDs1Group,
       "ciscoWanCesPortMIBCompliances": ciscoWanCesPortMIBCompliances,
       "ciscoWanCesPortCompliance": ciscoWanCesPortCompliance}
)
