# SNMP MIB module (CISCO-ENTITY-SENSOR-HISTORY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-SENSOR-HISTORY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:15:55 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

(EntitySensorValue,) = mibBuilder.importSymbols(
    "ENTITY-SENSOR-MIB",
    "EntitySensorValue")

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
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoEntitySensorHistoryMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 768)
)
if mibBuilder.loadTexts:
    ciscoEntitySensorHistoryMIB.setRevisions(
        ("2011-03-04 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoEntitySensorHistoryMIB.setLastUpdated("201103040000Z")
if mibBuilder.loadTexts:
    ciscoEntitySensorHistoryMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntitySensorHistoryMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntitySensorHistoryMIB.setDescription("This MIB module defines objects that describe collections and measurement information for each sensor supporting historical data collection. The sensor measurement either represents a measured value or a SMA (Simple Moving Average) value for a specified interval rate over a period of time. This MIB module defines two tables relating to sensor measured value, including: o ceshCollectionTable - contains data describing a collection of historic data for a sensor. o ceshCollectionIntervalTable - contains zero or more rows containing historic data for a sensor The figure below illustrates the relationship between these two tables. +----------------------------------------------+ | ceshCollectionTable | | +------------------------------------------+ | | | ceshCollectionEntry | | | | entPhysicalIndex = 3 | | | | ceshCollectionIntervalTime = 60 | | | | ceshCollectionIntervals = 60 | | | | ceshCollectionInvalidIntervals = 0 |-----+ | | ceshCollectionMaxIntervals = 60 | | | | | ceshCollectionElapsedTime = 20 | | | | | ceshCollectionAlgorithm = 3 | | | | +------------------------------------------+ | | | +------------------------------------------+ | | | | ceshCollectionEntry | | | | | entPhysicalIndex = 3 | | | | | ceshCollectionIntervalTime = 3660 | | | | | ceshCollectionIntervals = 2 |------------+ | | ceshCollectionInvalidIntervals = 0 | | | | | | ceshCollectionMaxIntervals = 60 | | | | | | ceshCollectionElapsedTime = 20 | | | | | | ceshCollectionAlgorithm = 4 | | | | | +------------------------------------------+ | | | +----------------------------------------------+ | | | | +----------------------------------------------+ | | | ceshCollectionIntervalTable | | | | +------------------------------------------+ | | | | | ceshCollectionIntervalEntry | | | | | | entPhysicalIndex = 3 |<----+ | | | ceshCollectionIntervalTime = 60 | | | | | | ceshCollectionIntervalNumber = 1 | | | | | | ceshCollectionIntervalSensorValue = 54 | | | | | | ceshCollectionIntervalTimeStamp = 1 | | | | | +------------------------------------------+ | | | | .................... <----+ | | skipped 58 entries <----+ | | .................... <----+ | | | | | | +------------------------------------------+ | | | | | ceshCollectionIntervalEntry | | | | | | entPhysicalIndex = 3 |<----+ | | | ceshCollectionIntervalTime = 60 | | | | | ceshCollectionIntervalNumber = 60 | | | | | ceshCollectionIntervalSensorValue = 54 | | | | | ceshCollectionIntervalTimeStamp = 60 | | | | +------------------------------------------+ | | | | | | +------------------------------------------+ | | | | ceshCollectionIntervalEntry | | | | | entPhysicalIndex = 3 |<-----------+ | | ceshCollectionIntervalTime = 3660 | | | | ceshCollectionIntervalNumber = 1 | | | | ceshCollectionIntervalSensorValue = 54 | | | | ceshCollectionIntervalTimeStamp = 60 | | | +------------------------------------------+ | +----------------------------------------------+ If the system samples a sensor every minute for one collection and every hour for another, then the ceshCollectionTable contains two entries describing the two collections.")


# Types definitions


# TEXTUAL-CONVENTIONS



class SensorHistoryCollectionAlgorithm(TextualConvention, Integer32):
    status = "current"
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
        *(("other", 1),
          ("unknown", 2),
          ("measured", 3),
          ("algoSMA", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention denotes an enumerated integer-value that describing the method used to collect historic data for a sensor. 'other' - The implementation of the MIB module using this textual convention does not recognize the historic data collection algorithm. 'unknown' - The system is not able to ascertain the historic data collection algorithm. 'measured' - A raw value. 'simpleAverage' - The system collects a simple moving average of the values sampled from the sensor."


# MIB Managed Objects in the order of their OIDs

_CiscoEntitySensorHistoryMIBObjects_ObjectIdentity = ObjectIdentity
ciscoEntitySensorHistoryMIBObjects = _CiscoEntitySensorHistoryMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0)
)
_CeshCollectionTable_Object = MibTable
ceshCollectionTable = _CeshCollectionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 1)
)
if mibBuilder.loadTexts:
    ceshCollectionTable.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionTable.setDescription("This table lists each collection of historic data maintained by the system for each supported sensor. This table has an expansion dependent relationship on the ceshCollectionIntervalTable, containing zero or more rows for each corresponding collection.")
_CeshCollectionEntry_Object = MibTableRow
ceshCollectionEntry = _CeshCollectionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 1, 1)
)
ceshCollectionEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionIntervalTime"),
)
if mibBuilder.loadTexts:
    ceshCollectionEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionEntry.setDescription("Each entry in the ceshCollectionTable contains collection attributes describing the collection. For each supported sensor, the system creates a row for each prescribed collection. This creation process happens at startup and following the insertion of a FRU containing sensors. The system destroys a row when it destroys the corresponding row in the entPhysicalTable, which can happen as the result of the removal of the FRU containing the sensor.")


class _CeshCollectionIntervalTime_Type(Unsigned32):
    """Custom type ceshCollectionIntervalTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CeshCollectionIntervalTime_Type.__name__ = "Unsigned32"
_CeshCollectionIntervalTime_Object = MibTableColumn
ceshCollectionIntervalTime = _CeshCollectionIntervalTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 1, 1, 1),
    _CeshCollectionIntervalTime_Type()
)
ceshCollectionIntervalTime.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceshCollectionIntervalTime.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionIntervalTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ceshCollectionIntervalTime.setDescription("This object indicates the length of the sampling interval for the collection.")
_CeshCollectionIntervals_Type = Gauge32
_CeshCollectionIntervals_Object = MibTableColumn
ceshCollectionIntervals = _CeshCollectionIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 1, 1, 2),
    _CeshCollectionIntervals_Type()
)
ceshCollectionIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceshCollectionIntervals.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionIntervals.setUnits("intervals")
if mibBuilder.loadTexts:
    ceshCollectionIntervals.setDescription("This object indicates the number of intervals for which data has been collected.")
_CeshCollectionInvalidIntervals_Type = Gauge32
_CeshCollectionInvalidIntervals_Object = MibTableColumn
ceshCollectionInvalidIntervals = _CeshCollectionInvalidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 1, 1, 3),
    _CeshCollectionInvalidIntervals_Type()
)
ceshCollectionInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceshCollectionInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionInvalidIntervals.setUnits("intervals")
if mibBuilder.loadTexts:
    ceshCollectionInvalidIntervals.setDescription("This object indicates the number of intervals in the range of '0' to the value of the corresponding instance of ceshCollectionIntervals, for which no data is available. The value of this column will typically be '0', except in certain circumstances when some intervals are not available.")


class _CeshCollectionMaxIntervals_Type(Unsigned32):
    """Custom type ceshCollectionMaxIntervals based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CeshCollectionMaxIntervals_Type.__name__ = "Unsigned32"
_CeshCollectionMaxIntervals_Object = MibTableColumn
ceshCollectionMaxIntervals = _CeshCollectionMaxIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 1, 1, 4),
    _CeshCollectionMaxIntervals_Type()
)
ceshCollectionMaxIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceshCollectionMaxIntervals.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionMaxIntervals.setUnits("intervals")
if mibBuilder.loadTexts:
    ceshCollectionMaxIntervals.setDescription("This object indicates the maximum number of intervals maintained for the collection.")
_CeshCollectionElapsedTime_Type = Gauge32
_CeshCollectionElapsedTime_Object = MibTableColumn
ceshCollectionElapsedTime = _CeshCollectionElapsedTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 1, 1, 5),
    _CeshCollectionElapsedTime_Type()
)
ceshCollectionElapsedTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceshCollectionElapsedTime.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionElapsedTime.setUnits("seconds")
if mibBuilder.loadTexts:
    ceshCollectionElapsedTime.setDescription("This object indicates the time that has elapsed since the beginning of the current interval.")
_CeshCollectionAlgorithm_Type = SensorHistoryCollectionAlgorithm
_CeshCollectionAlgorithm_Object = MibTableColumn
ceshCollectionAlgorithm = _CeshCollectionAlgorithm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 1, 1, 6),
    _CeshCollectionAlgorithm_Type()
)
ceshCollectionAlgorithm.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceshCollectionAlgorithm.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionAlgorithm.setDescription("This object indicates the algorithm used in collecting historic data from the corresponding sensor.")
_CeshCollectionIntervalTable_Object = MibTable
ceshCollectionIntervalTable = _CeshCollectionIntervalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 2)
)
if mibBuilder.loadTexts:
    ceshCollectionIntervalTable.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionIntervalTable.setDescription("This table contains the historic data for each collection maintained by the system. This table has an expansion dependent relationship on the ceshCollectionTable, containing zero or more rows for each corresponding collection.")
_CeshCollectionIntervalEntry_Object = MibTableRow
ceshCollectionIntervalEntry = _CeshCollectionIntervalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 2, 1)
)
ceshCollectionIntervalEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionIntervalTime"),
    (0, "CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionIntervalNumber"),
)
if mibBuilder.loadTexts:
    ceshCollectionIntervalEntry.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionIntervalEntry.setDescription("An entry describes the data collected for an interval. The system creates a row in the ceshCollectionIntervalTable after it has sampled a sample for a given collection. The maximum allowable entries for a collection should be less than or equal to the value specified by ceshCollectionMaxIntervals instance. Once number of entries is equal to ceshCollectionMaxIntervals, then the system destroys the lease recent row from the collection before creating a new one. An agent destroys all conceptual entries corresponding to a physical entity upon removal of the physical entity.")


class _CeshCollectionIntervalNumber_Type(Unsigned32):
    """Custom type ceshCollectionIntervalNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CeshCollectionIntervalNumber_Type.__name__ = "Unsigned32"
_CeshCollectionIntervalNumber_Object = MibTableColumn
ceshCollectionIntervalNumber = _CeshCollectionIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 2, 1, 1),
    _CeshCollectionIntervalNumber_Type()
)
ceshCollectionIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ceshCollectionIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionIntervalNumber.setDescription("This object indicates the interval number identifying the interval. The interval identified by the value '1' represents the most recent interval, and the interval identified by the value (n) represents the interval immediately preceding the interval identified by the value (n-1).")
_CeshCollectionIntervalSensorValue_Type = EntitySensorValue
_CeshCollectionIntervalSensorValue_Object = MibTableColumn
ceshCollectionIntervalSensorValue = _CeshCollectionIntervalSensorValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 2, 1, 2),
    _CeshCollectionIntervalSensorValue_Type()
)
ceshCollectionIntervalSensorValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceshCollectionIntervalSensorValue.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionIntervalSensorValue.setReference("RFC3433")
if mibBuilder.loadTexts:
    ceshCollectionIntervalSensorValue.setDescription("This object indicates the sensor value for the corresponding physical entity during the interval. To correctly display or interpret this variable's value, you must also know the sensor's type, scale, and precision indicated by the corresponding entry in the entPhySensorTable (defined by the ENTITY-SENSOR-MIB) or entSensorValueTable (defined by the CISCO-ENTITY-SENSOR-MIB).")
_CeshCollectionIntervalTimeStamp_Type = TimeStamp
_CeshCollectionIntervalTimeStamp_Object = MibTableColumn
ceshCollectionIntervalTimeStamp = _CeshCollectionIntervalTimeStamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 0, 2, 1, 3),
    _CeshCollectionIntervalTimeStamp_Type()
)
ceshCollectionIntervalTimeStamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ceshCollectionIntervalTimeStamp.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionIntervalTimeStamp.setDescription("This object indicates the value of sysUpTime when the system sampled the corresponding sensor.")
_CiscoEntitySensorHistoryMIBConform_ObjectIdentity = ObjectIdentity
ciscoEntitySensorHistoryMIBConform = _CiscoEntitySensorHistoryMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 1)
)
_CiscoEntitySensorHistoryMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoEntitySensorHistoryMIBCompliances = _CiscoEntitySensorHistoryMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 1, 1)
)
_CiscoEntitySensorHistoryMIBGroups_ObjectIdentity = ObjectIdentity
ciscoEntitySensorHistoryMIBGroups = _CiscoEntitySensorHistoryMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 1, 2)
)

# Managed Objects groups

ceshCollectionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 1, 2, 1)
)
ceshCollectionGroup.setObjects(
      *(("CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionElapsedTime"),
        ("CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionIntervals"),
        ("CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionInvalidIntervals"),
        ("CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionAlgorithm"),
        ("CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionMaxIntervals"))
)
if mibBuilder.loadTexts:
    ceshCollectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionGroup.setDescription("This group contains collection of attribute objects related to entity sensor history collection")

ceshCollectionIntervalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 1, 2, 2)
)
ceshCollectionIntervalGroup.setObjects(
      *(("CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionIntervalTimeStamp"),
        ("CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionIntervalSensorValue"))
)
if mibBuilder.loadTexts:
    ceshCollectionIntervalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ceshCollectionIntervalGroup.setDescription("This group contains collection of interval objects related to entity sensor history collection")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoEntitySensorHistoryCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 768, 1, 1, 1)
)
ciscoEntitySensorHistoryCompliance.setObjects(
      *(("CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionGroup"),
        ("CISCO-ENTITY-SENSOR-HISTORY-MIB", "ceshCollectionIntervalGroup"))
)
if mibBuilder.loadTexts:
    ciscoEntitySensorHistoryCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoEntitySensorHistoryCompliance.setDescription("Describes the requirements for conformance to the Entity Sensor History Collection MIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-SENSOR-HISTORY-MIB",
    **{"SensorHistoryCollectionAlgorithm": SensorHistoryCollectionAlgorithm,
       "ciscoEntitySensorHistoryMIB": ciscoEntitySensorHistoryMIB,
       "ciscoEntitySensorHistoryMIBObjects": ciscoEntitySensorHistoryMIBObjects,
       "ceshCollectionTable": ceshCollectionTable,
       "ceshCollectionEntry": ceshCollectionEntry,
       "ceshCollectionIntervalTime": ceshCollectionIntervalTime,
       "ceshCollectionIntervals": ceshCollectionIntervals,
       "ceshCollectionInvalidIntervals": ceshCollectionInvalidIntervals,
       "ceshCollectionMaxIntervals": ceshCollectionMaxIntervals,
       "ceshCollectionElapsedTime": ceshCollectionElapsedTime,
       "ceshCollectionAlgorithm": ceshCollectionAlgorithm,
       "ceshCollectionIntervalTable": ceshCollectionIntervalTable,
       "ceshCollectionIntervalEntry": ceshCollectionIntervalEntry,
       "ceshCollectionIntervalNumber": ceshCollectionIntervalNumber,
       "ceshCollectionIntervalSensorValue": ceshCollectionIntervalSensorValue,
       "ceshCollectionIntervalTimeStamp": ceshCollectionIntervalTimeStamp,
       "ciscoEntitySensorHistoryMIBConform": ciscoEntitySensorHistoryMIBConform,
       "ciscoEntitySensorHistoryMIBCompliances": ciscoEntitySensorHistoryMIBCompliances,
       "ciscoEntitySensorHistoryCompliance": ciscoEntitySensorHistoryCompliance,
       "ciscoEntitySensorHistoryMIBGroups": ciscoEntitySensorHistoryMIBGroups,
       "ceshCollectionGroup": ceshCollectionGroup,
       "ceshCollectionIntervalGroup": ceshCollectionIntervalGroup}
)
