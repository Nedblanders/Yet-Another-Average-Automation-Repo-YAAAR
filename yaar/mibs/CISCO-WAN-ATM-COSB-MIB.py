# SNMP MIB module (CISCO-WAN-ATM-COSB-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-ATM-COSB-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:18:21 2026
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

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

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

ciscoWanAtmCosbMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 16)
)
if mibBuilder.loadTexts:
    ciscoWanAtmCosbMIB.setRevisions(
        ("2003-03-21 00:00",
         "2002-06-10 00:00",
         "2000-04-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoWanAtmCosbMIB.setLastUpdated("200303210000Z")
if mibBuilder.loadTexts:
    ciscoWanAtmCosbMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanAtmCosbMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanAtmCosbMIB.setDescription("The MIB to manage CoS(Class of Service) queue/buffer related parameters. One or more virtual interfaces may exist on a physical interface or a channelized interface. Every virtual interface has certain number (e.g. 16) of CoS queues. These queues are also known as Class Of Service Buffers. Every COS queue maps to an ATM trafiic type such as CBR, VBR-rt, ABR etc. These COS queues are used to provide QOS (quality of service), depending on the corresponding ATM trafiic type. This MIB provides management functionality such as Threshold Crossing Alarms(TCA) for cell discards and interval statistics for these COS queues.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWanAtmCosbMIBObjects_ObjectIdentity = ObjectIdentity
ciscoWanAtmCosbMIBObjects = _CiscoWanAtmCosbMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1)
)
_CwacConfig_ObjectIdentity = ObjectIdentity
cwacConfig = _CwacConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 1)
)
_CwacStatistics_ObjectIdentity = ObjectIdentity
cwacStatistics = _CwacStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2)
)
_CwacStatsAlarmConfgTable_Object = MibTable
cwacStatsAlarmConfgTable = _CwacStatsAlarmConfgTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cwacStatsAlarmConfgTable.setStatus("current")
if mibBuilder.loadTexts:
    cwacStatsAlarmConfgTable.setDescription("This table contains alarm configuration parameters related to CoS queue. Entries in this table are automatically created when a new virtual interface is added.")
_CwacStatsAlarmConfgEntry_Object = MibTableRow
cwacStatsAlarmConfgEntry = _CwacStatsAlarmConfgEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 1, 1)
)
cwacStatsAlarmConfgEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-ATM-COSB-MIB", "cwacCosbIndex"),
)
if mibBuilder.loadTexts:
    cwacStatsAlarmConfgEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwacStatsAlarmConfgEntry.setDescription("An entry in CoS queue alarm configuration table. This table is indexed by ifIndex, that belongs to the ifTable entry with ifType value atmVirtual(149), and cwacCosbIndex.")


class _CwacCosbIndex_Type(Integer32):
    """Custom type cwacCosbIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_CwacCosbIndex_Type.__name__ = "Integer32"
_CwacCosbIndex_Object = MibTableColumn
cwacCosbIndex = _CwacCosbIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 1, 1, 1),
    _CwacCosbIndex_Type()
)
cwacCosbIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwacCosbIndex.setStatus("current")
if mibBuilder.loadTexts:
    cwacCosbIndex.setDescription("This is the CoS queue number to which this entry belongs.")


class _CwacCosbCurrentCellsDiscThres_Type(Integer32):
    """Custom type cwacCosbCurrentCellsDiscThres based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CwacCosbCurrentCellsDiscThres_Type.__name__ = "Integer32"
_CwacCosbCurrentCellsDiscThres_Object = MibTableColumn
cwacCosbCurrentCellsDiscThres = _CwacCosbCurrentCellsDiscThres_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 1, 1, 2),
    _CwacCosbCurrentCellsDiscThres_Type()
)
cwacCosbCurrentCellsDiscThres.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cwacCosbCurrentCellsDiscThres.setStatus("current")
if mibBuilder.loadTexts:
    cwacCosbCurrentCellsDiscThres.setDescription("This object indicates the threshold for cell discards for the current 15-min interval, above which alarm is generated.")


class _CwacStatsAlarmStatus_Type(Integer32):
    """Custom type cwacStatsAlarmStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CwacStatsAlarmStatus_Type.__name__ = "Integer32"
_CwacStatsAlarmStatus_Object = MibTableColumn
cwacStatsAlarmStatus = _CwacStatsAlarmStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 1, 1, 3),
    _CwacStatsAlarmStatus_Type()
)
cwacStatsAlarmStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacStatsAlarmStatus.setStatus("current")
if mibBuilder.loadTexts:
    cwacStatsAlarmStatus.setDescription("This is a bitmap that shows the status of TCA(Threshold Crossing Alarm) of current queue. This bitmap is sent as part of the trap that is generated as part of TCA being raised. Bit assignmed is as follows: ---------------------------- 1 Cell discard 15 minute threshold was exceeded. ")


class _CwacValidIntervals_Type(Integer32):
    """Custom type cwacValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CwacValidIntervals_Type.__name__ = "Integer32"
_CwacValidIntervals_Object = MibTableColumn
cwacValidIntervals = _CwacValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 1, 1, 4),
    _CwacValidIntervals_Type()
)
cwacValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    cwacValidIntervals.setDescription("The number of previous intervals for which valid data has been stored.")
_CwacIntervalTable_Object = MibTable
cwacIntervalTable = _CwacIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cwacIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    cwacIntervalTable.setDescription("This table reflects interval statistics associated with each of the CoS queues. Entries in this table are automatically created when a new virtual interface is added.")
_CwacIntervalEntry_Object = MibTableRow
cwacIntervalEntry = _CwacIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1)
)
cwacIntervalEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-WAN-ATM-COSB-MIB", "cwacCosbIndex"),
    (0, "CISCO-WAN-ATM-COSB-MIB", "cwacIntervalNumber"),
)
if mibBuilder.loadTexts:
    cwacIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cwacIntervalEntry.setDescription("An entry for per virtual interface CoS queue interval statistics. In addition to the current 15-minute interval bucket, the previous 24 hours worth of 15-minute interval buckets are collected for each vitual interface. This table is indexed by ifIndex, that belongs to the ifTable entry with ifType value atmVirtual(149), cwacCosbIndex and cwacIntervalNumber.")


class _CwacIntervalNumber_Type(Integer32):
    """Custom type cwacIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CwacIntervalNumber_Type.__name__ = "Integer32"
_CwacIntervalNumber_Object = MibTableColumn
cwacIntervalNumber = _CwacIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 1),
    _CwacIntervalNumber_Type()
)
cwacIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cwacIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    cwacIntervalNumber.setDescription("A number used to uniquely identify per virtual interface CoS queue interval statistics. 0 is used to identify the current 15-minute interval. 1-96 identify the previous 24 hours of 15-minute interval buckets.")
_CwacIntCellArrivals_Type = Counter32
_CwacIntCellArrivals_Object = MibTableColumn
cwacIntCellArrivals = _CwacIntCellArrivals_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 2),
    _CwacIntCellArrivals_Type()
)
cwacIntCellArrivals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacIntCellArrivals.setStatus("current")
if mibBuilder.loadTexts:
    cwacIntCellArrivals.setDescription("The number of cells arrived at the queue during a particular 15 minute interval.")
_CwacIntCellDiscards_Type = Counter32
_CwacIntCellDiscards_Object = MibTableColumn
cwacIntCellDiscards = _CwacIntCellDiscards_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 3),
    _CwacIntCellDiscards_Type()
)
cwacIntCellDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacIntCellDiscards.setStatus("current")
if mibBuilder.loadTexts:
    cwacIntCellDiscards.setDescription("The number of cells discarded due to congestion during a particular 15 minute interval.")
_CwacIntCellDeparts_Type = Counter32
_CwacIntCellDeparts_Object = MibTableColumn
cwacIntCellDeparts = _CwacIntCellDeparts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 4),
    _CwacIntCellDeparts_Type()
)
cwacIntCellDeparts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacIntCellDeparts.setStatus("current")
if mibBuilder.loadTexts:
    cwacIntCellDeparts.setDescription("The number of cells that left the QBIN during a particular 15 minute interval.")
_CwacHighIntCellArrivals_Type = Counter32
_CwacHighIntCellArrivals_Object = MibTableColumn
cwacHighIntCellArrivals = _CwacHighIntCellArrivals_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 5),
    _CwacHighIntCellArrivals_Type()
)
cwacHighIntCellArrivals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacHighIntCellArrivals.setStatus("current")
if mibBuilder.loadTexts:
    cwacHighIntCellArrivals.setDescription("The upper 32-bits of the number of cells arrived at the queue during a particular 15-minute interval.")
_CwacHighIntCellDiscards_Type = Counter32
_CwacHighIntCellDiscards_Object = MibTableColumn
cwacHighIntCellDiscards = _CwacHighIntCellDiscards_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 6),
    _CwacHighIntCellDiscards_Type()
)
cwacHighIntCellDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacHighIntCellDiscards.setStatus("current")
if mibBuilder.loadTexts:
    cwacHighIntCellDiscards.setDescription("The upper 32-bits of the number of cells discarded due to congestion during a particular 15-minute interval.")
_CwacHighIntCellDeparts_Type = Counter32
_CwacHighIntCellDeparts_Object = MibTableColumn
cwacHighIntCellDeparts = _CwacHighIntCellDeparts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 7),
    _CwacHighIntCellDeparts_Type()
)
cwacHighIntCellDeparts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacHighIntCellDeparts.setStatus("current")
if mibBuilder.loadTexts:
    cwacHighIntCellDeparts.setDescription("The upper 32-bits of the number of cells that left the QBIN during a particular 15-minute interval.")
_CwacHCIntCellArrivals_Type = Counter64
_CwacHCIntCellArrivals_Object = MibTableColumn
cwacHCIntCellArrivals = _CwacHCIntCellArrivals_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 8),
    _CwacHCIntCellArrivals_Type()
)
cwacHCIntCellArrivals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacHCIntCellArrivals.setStatus("current")
if mibBuilder.loadTexts:
    cwacHCIntCellArrivals.setDescription("The 64 bit value of the number of cells arriving at the queue during a particular 15-minute interval.")
_CwacHCIntCellDiscards_Type = Counter64
_CwacHCIntCellDiscards_Object = MibTableColumn
cwacHCIntCellDiscards = _CwacHCIntCellDiscards_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 9),
    _CwacHCIntCellDiscards_Type()
)
cwacHCIntCellDiscards.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacHCIntCellDiscards.setStatus("current")
if mibBuilder.loadTexts:
    cwacHCIntCellDiscards.setDescription("The 64 bit value of the number of cells discarded due to congestion during a particular 15-minute interval.")
_CwacHCIntCellDeparts_Type = Counter64
_CwacHCIntCellDeparts_Object = MibTableColumn
cwacHCIntCellDeparts = _CwacHCIntCellDeparts_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 1, 2, 2, 1, 10),
    _CwacHCIntCellDeparts_Type()
)
cwacHCIntCellDeparts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cwacHCIntCellDeparts.setStatus("current")
if mibBuilder.loadTexts:
    cwacHCIntCellDeparts.setDescription("The 64 bit value of the number of cells that left the QBIN during a particular 15-minute interval.")
_CiscoWanAtmCosbMIBConformance_ObjectIdentity = ObjectIdentity
ciscoWanAtmCosbMIBConformance = _CiscoWanAtmCosbMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 2)
)
_CiscoWanAtmCosbMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoWanAtmCosbMIBCompliances = _CiscoWanAtmCosbMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 2, 1)
)
_CiscoWanAtmCosbMIBGroups_ObjectIdentity = ObjectIdentity
ciscoWanAtmCosbMIBGroups = _CiscoWanAtmCosbMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 2, 2)
)

# Managed Objects groups

ciscoWanAtmCosbAlarmMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 2, 2, 1)
)
ciscoWanAtmCosbAlarmMIBGroup.setObjects(
      *(("CISCO-WAN-ATM-COSB-MIB", "cwacCosbCurrentCellsDiscThres"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacStatsAlarmStatus"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacValidIntervals"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacIntCellArrivals"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacIntCellDiscards"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacIntCellDeparts"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmCosbAlarmMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoWanAtmCosbAlarmMIBGroup.setDescription("The statistical per virtual interface CoS queue alarm group.")

ciscoWanAtmCosbAlarmMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 2, 2, 2)
)
ciscoWanAtmCosbAlarmMIBGroup1.setObjects(
      *(("CISCO-WAN-ATM-COSB-MIB", "cwacCosbCurrentCellsDiscThres"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacStatsAlarmStatus"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacValidIntervals"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacIntCellArrivals"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacIntCellDiscards"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacIntCellDeparts"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacHighIntCellArrivals"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacHighIntCellDiscards"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacHighIntCellDeparts"))
)
if mibBuilder.loadTexts:
    ciscoWanAtmCosbAlarmMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanAtmCosbAlarmMIBGroup1.setDescription("The statistical per virtual interface CoS queue alarm group.")

ciscoHCWanAtmCosbAlarmMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 2, 2, 3)
)
ciscoHCWanAtmCosbAlarmMIBGroup.setObjects(
      *(("CISCO-WAN-ATM-COSB-MIB", "cwacHCIntCellArrivals"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacHCIntCellDiscards"),
        ("CISCO-WAN-ATM-COSB-MIB", "cwacHCIntCellDeparts"))
)
if mibBuilder.loadTexts:
    ciscoHCWanAtmCosbAlarmMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHCWanAtmCosbAlarmMIBGroup.setDescription("The statistical per virtual interface CoS queue alarm group.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoWanAtmCosbMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 2, 1, 1)
)
ciscoWanAtmCosbMIBCompliance.setObjects(
    ("CISCO-WAN-ATM-COSB-MIB", "ciscoWanAtmCosbAlarmMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoWanAtmCosbMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoWanAtmCosbMIBCompliance.setDescription("The Compliance statement for CoS queue configuration group.")

ciscoWanAtmCosbMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 16, 2, 1, 2)
)
ciscoWanAtmCosbMIBCompliance1.setObjects(
    ("CISCO-WAN-ATM-COSB-MIB", "ciscoWanAtmCosbAlarmMIBGroup1")
)
if mibBuilder.loadTexts:
    ciscoWanAtmCosbMIBCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoWanAtmCosbMIBCompliance1.setDescription("The Compliance statement for CoS queue configuration group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-ATM-COSB-MIB",
    **{"ciscoWanAtmCosbMIB": ciscoWanAtmCosbMIB,
       "ciscoWanAtmCosbMIBObjects": ciscoWanAtmCosbMIBObjects,
       "cwacConfig": cwacConfig,
       "cwacStatistics": cwacStatistics,
       "cwacStatsAlarmConfgTable": cwacStatsAlarmConfgTable,
       "cwacStatsAlarmConfgEntry": cwacStatsAlarmConfgEntry,
       "cwacCosbIndex": cwacCosbIndex,
       "cwacCosbCurrentCellsDiscThres": cwacCosbCurrentCellsDiscThres,
       "cwacStatsAlarmStatus": cwacStatsAlarmStatus,
       "cwacValidIntervals": cwacValidIntervals,
       "cwacIntervalTable": cwacIntervalTable,
       "cwacIntervalEntry": cwacIntervalEntry,
       "cwacIntervalNumber": cwacIntervalNumber,
       "cwacIntCellArrivals": cwacIntCellArrivals,
       "cwacIntCellDiscards": cwacIntCellDiscards,
       "cwacIntCellDeparts": cwacIntCellDeparts,
       "cwacHighIntCellArrivals": cwacHighIntCellArrivals,
       "cwacHighIntCellDiscards": cwacHighIntCellDiscards,
       "cwacHighIntCellDeparts": cwacHighIntCellDeparts,
       "cwacHCIntCellArrivals": cwacHCIntCellArrivals,
       "cwacHCIntCellDiscards": cwacHCIntCellDiscards,
       "cwacHCIntCellDeparts": cwacHCIntCellDeparts,
       "ciscoWanAtmCosbMIBConformance": ciscoWanAtmCosbMIBConformance,
       "ciscoWanAtmCosbMIBCompliances": ciscoWanAtmCosbMIBCompliances,
       "ciscoWanAtmCosbMIBCompliance": ciscoWanAtmCosbMIBCompliance,
       "ciscoWanAtmCosbMIBCompliance1": ciscoWanAtmCosbMIBCompliance1,
       "ciscoWanAtmCosbMIBGroups": ciscoWanAtmCosbMIBGroups,
       "ciscoWanAtmCosbAlarmMIBGroup": ciscoWanAtmCosbAlarmMIBGroup,
       "ciscoWanAtmCosbAlarmMIBGroup1": ciscoWanAtmCosbAlarmMIBGroup1,
       "ciscoHCWanAtmCosbAlarmMIBGroup": ciscoHCWanAtmCosbAlarmMIBGroup}
)
