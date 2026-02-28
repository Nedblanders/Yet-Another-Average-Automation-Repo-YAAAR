# SNMP MIB module (CISCO-P2P-IF-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-P2P-IF-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:55:28 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoP2PIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 668)
)
if mibBuilder.loadTexts:
    ciscoP2PIfMIB.setRevisions(
        ("2008-08-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoP2PIfMIB.setLastUpdated("200808120000Z")
if mibBuilder.loadTexts:
    ciscoP2PIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoP2PIfMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: q-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoP2PIfMIB.setDescription("The Point to Point Interface MIB module. This MIB manages the generic objects for Serial link or SONET/SDH like point to point network interfaces with the encapsulations of PPP (Point to Point Protocol), HDLC (High Level Data Link Control) or cHDLC (CIsco extension to High Level Data Link Control) framing. Acronyms and terms: FCS - Frame Check Sequence. The frame check sequence is used to ensure that the data received is actually the data sent. CRC - Cyclic Redundancy Check. The transmitting system processes the frame check sequence portion of the frame through an algorithm called a CRC (Cyclic Redundancy Check). One of the usages of CRC is in the following PPP/HLDC over SONET/SDH example. +----+ | PPP| FCS Bit SONET/SDH |HDLC|=> Generation => Stuffing => Scrambling => Framing +----+ CRC 16,32")


# Types definitions


# TEXTUAL-CONVENTIONS



class Cp2pIfCrcMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("crc16", 1),
          ("crc32", 2))
    )

    if mibBuilder.loadTexts:
        description = "Specifies the CRC mode of Cyclic Redundancy Check. crc16 - 16-bit CRC. crc32 - 32-bit CRC."
    if mibBuilder.loadTexts:
        reference = "RFC-2615, PPP over SONET/SDH: Section 5. Configuration Details."


class Cp2pIfScramblingMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated value of the Scrambling encryption mode of an interface. on - scrambling encryption enabled. off - scrambling encryption disabled."
    if mibBuilder.loadTexts:
        reference = "RFC-2615, PPP over SONET/SDH: Section 4. X**43 + 1 Scrambler Description."


# MIB Managed Objects in the order of their OIDs

_CiscoP2PIfMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoP2PIfMIBNotifs = _CiscoP2PIfMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 0)
)
_CiscoP2PIfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoP2PIfMIBObjects = _CiscoP2PIfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1)
)
_Cp2pIfGeneralObjects_ObjectIdentity = ObjectIdentity
cp2pIfGeneralObjects = _Cp2pIfGeneralObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1, 1)
)
_Cp2pIfCfgTable_Object = MibTable
cp2pIfCfgTable = _Cp2pIfCfgTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cp2pIfCfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cp2pIfCfgTable.setDescription("The Point to Point generic Configuration Table. It contains the standard configuration information of the Point to Point interface.")
_Cp2pIfCfgEntry_Object = MibTableRow
cp2pIfCfgEntry = _Cp2pIfCfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1, 1, 1, 1)
)
cp2pIfCfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cp2pIfCfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cp2pIfCfgEntry.setDescription("An entry in the configuration table for each Point to Point interface. The entry is created when the Point to Point related interface is created in ifTable. The possible ifType of point to point interface are listed as follows: [1] ppp(23) [2] hdlc(118) [3] propPointToPointSerial(22)")


class _Cp2pIfCfgCrcMode_Type(Cp2pIfCrcMode):
    """Custom type cp2pIfCfgCrcMode based on Cp2pIfCrcMode"""
    defaultValue = 2


_Cp2pIfCfgCrcMode_Type.__name__ = "Cp2pIfCrcMode"
_Cp2pIfCfgCrcMode_Object = MibTableColumn
cp2pIfCfgCrcMode = _Cp2pIfCfgCrcMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1, 1, 1, 1, 1),
    _Cp2pIfCfgCrcMode_Type()
)
cp2pIfCfgCrcMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cp2pIfCfgCrcMode.setStatus("current")
if mibBuilder.loadTexts:
    cp2pIfCfgCrcMode.setDescription("Specifies the CRC mode for the FCS generation of a packet sending via the Point to point interface.")


class _Cp2pIfCfgScramblingMode_Type(Cp2pIfScramblingMode):
    """Custom type cp2pIfCfgScramblingMode based on Cp2pIfScramblingMode"""
    defaultValue = 2


_Cp2pIfCfgScramblingMode_Type.__name__ = "Cp2pIfScramblingMode"
_Cp2pIfCfgScramblingMode_Object = MibTableColumn
cp2pIfCfgScramblingMode = _Cp2pIfCfgScramblingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1, 1, 1, 1, 2),
    _Cp2pIfCfgScramblingMode_Type()
)
cp2pIfCfgScramblingMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cp2pIfCfgScramblingMode.setStatus("current")
if mibBuilder.loadTexts:
    cp2pIfCfgScramblingMode.setDescription("Specifies the scrambling encryption mode of the point to point interface.")


class _Cp2pIfCfgTransmitDelay_Type(Unsigned32):
    """Custom type cp2pIfCfgTransmitDelay based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 18000),
    )


_Cp2pIfCfgTransmitDelay_Type.__name__ = "Unsigned32"
_Cp2pIfCfgTransmitDelay_Object = MibTableColumn
cp2pIfCfgTransmitDelay = _Cp2pIfCfgTransmitDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1, 1, 1, 1, 3),
    _Cp2pIfCfgTransmitDelay_Type()
)
cp2pIfCfgTransmitDelay.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cp2pIfCfgTransmitDelay.setStatus("current")
if mibBuilder.loadTexts:
    cp2pIfCfgTransmitDelay.setUnits("microseconds")
if mibBuilder.loadTexts:
    cp2pIfCfgTransmitDelay.setDescription("Specified the minimum delay after sending a packet via the point to point interface. The value of '0' indicates the transmit delay of packet is disabled.")
_Cp2pIfStatsTable_Object = MibTable
cp2pIfStatsTable = _Cp2pIfStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cp2pIfStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cp2pIfStatsTable.setDescription("The Point to Point Interface Statistics Table. It contains statistics information of a Point to Point interface including the error statistics.")
_Cp2pIfStatsEntry_Object = MibTableRow
cp2pIfStatsEntry = _Cp2pIfStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cp2pIfStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cp2pIfStatsEntry.setDescription("An entry in the statistics table for each Point to Point interface.")
_Cp2pIfStatsInCrcErrors_Type = Counter32
_Cp2pIfStatsInCrcErrors_Object = MibTableColumn
cp2pIfStatsInCrcErrors = _Cp2pIfStatsInCrcErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 1, 1, 2, 1, 1),
    _Cp2pIfStatsInCrcErrors_Type()
)
cp2pIfStatsInCrcErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cp2pIfStatsInCrcErrors.setStatus("current")
if mibBuilder.loadTexts:
    cp2pIfStatsInCrcErrors.setDescription("Accumulated number of CRC errors that are detected on the received packets via the Point to Point interface since system startup.")
_CiscoP2PIfMIBConformance_ObjectIdentity = ObjectIdentity
ciscoP2PIfMIBConformance = _CiscoP2PIfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 3)
)
_CiscoP2PIfMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoP2PIfMIBCompliances = _CiscoP2PIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 3, 1)
)
_CiscoP2PIfMIBGroups_ObjectIdentity = ObjectIdentity
ciscoP2PIfMIBGroups = _CiscoP2PIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 3, 2)
)
cp2pIfCfgEntry.registerAugmentions(
    ("CISCO-P2P-IF-MIB",
     "cp2pIfStatsEntry")
)
cp2pIfStatsEntry.setIndexNames(*cp2pIfCfgEntry.getIndexNames())

# Managed Objects groups

ciscoP2PIfMIBGeneralGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 3, 2, 1)
)
ciscoP2PIfMIBGeneralGroup.setObjects(
      *(("CISCO-P2P-IF-MIB", "cp2pIfCfgCrcMode"),
        ("CISCO-P2P-IF-MIB", "cp2pIfCfgScramblingMode"),
        ("CISCO-P2P-IF-MIB", "cp2pIfCfgTransmitDelay"),
        ("CISCO-P2P-IF-MIB", "cp2pIfStatsInCrcErrors"))
)
if mibBuilder.loadTexts:
    ciscoP2PIfMIBGeneralGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoP2PIfMIBGeneralGroup.setDescription("The collection of objects providing general information about the Cisco Point to Point interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoP2PIfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 668, 3, 1, 1)
)
ciscoP2PIfMIBCompliance.setObjects(
    ("CISCO-P2P-IF-MIB", "ciscoP2PIfMIBGeneralGroup")
)
if mibBuilder.loadTexts:
    ciscoP2PIfMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoP2PIfMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Point to Point interface MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-P2P-IF-MIB",
    **{"Cp2pIfCrcMode": Cp2pIfCrcMode,
       "Cp2pIfScramblingMode": Cp2pIfScramblingMode,
       "ciscoP2PIfMIB": ciscoP2PIfMIB,
       "ciscoP2PIfMIBNotifs": ciscoP2PIfMIBNotifs,
       "ciscoP2PIfMIBObjects": ciscoP2PIfMIBObjects,
       "cp2pIfGeneralObjects": cp2pIfGeneralObjects,
       "cp2pIfCfgTable": cp2pIfCfgTable,
       "cp2pIfCfgEntry": cp2pIfCfgEntry,
       "cp2pIfCfgCrcMode": cp2pIfCfgCrcMode,
       "cp2pIfCfgScramblingMode": cp2pIfCfgScramblingMode,
       "cp2pIfCfgTransmitDelay": cp2pIfCfgTransmitDelay,
       "cp2pIfStatsTable": cp2pIfStatsTable,
       "cp2pIfStatsEntry": cp2pIfStatsEntry,
       "cp2pIfStatsInCrcErrors": cp2pIfStatsInCrcErrors,
       "ciscoP2PIfMIBConformance": ciscoP2PIfMIBConformance,
       "ciscoP2PIfMIBCompliances": ciscoP2PIfMIBCompliances,
       "ciscoP2PIfMIBCompliance": ciscoP2PIfMIBCompliance,
       "ciscoP2PIfMIBGroups": ciscoP2PIfMIBGroups,
       "ciscoP2PIfMIBGeneralGroup": ciscoP2PIfMIBGeneralGroup}
)
